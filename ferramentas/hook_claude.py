#!/usr/bin/env python3
"""Hook PreToolUse do Claude Code (motor/versionamento.md, seção 8.7).

Recebe no stdin o JSON da ferramenta que o agente vai usar e decide antes de ela rodar.
Saída 2 bloqueia a ação e devolve a mensagem ao agente; saída 0 deixa seguir.

- git push: roda o verificador; falhou, o push não sai.
- ANTHROPIC_API_KEY definida ou claude --bare: bloqueado sempre (regra de custo).
- Edit/Write em motor/ de uma escola: bloqueado; o motor só muda pelo /atualizar.
- Edit/Write no painel, no nível ou num módulo: bloqueado; são gerados pelo escola.py.
- Edit/Write em .claude/skills/: bloqueado; é cópia de .agents/skills/ (verificar.py --corrigir-skills).
- Edit/Write numa skill do Mestre de uma escola: bloqueado; vem do template pelo /atualizar.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILLS_DO_MESTRE = ("conferir-escola", "registrar-sessao", "avaliacao-pre-registrada", "revisao-espacada",
                    "novo-curso", "sugestoes", "atualizar-motor", "voltar-versao")


def bloquear(msg: str) -> int:
    print(msg, file=sys.stderr)
    return 2


def main() -> int:
    try:
        dados = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    ferramenta = dados.get("tool_name", "")
    entrada = dados.get("tool_input", {}) or {}

    if ferramenta == "Bash":
        cmd = entrada.get("command", "")
        if re.search(r"(export\s+|^|\s)ANTHROPIC_API_KEY\s*=", cmd) or re.search(r"\bclaude\s+(.*\s)?--bare\b", cmd):
            return bloquear("Bloqueado pela regra de custo: nada de ANTHROPIC_API_KEY nem claude --bare (motor/seguranca.md).")
        if re.search(r"\bgit\b[^;&|]*\bpush\b", cmd):
            r = subprocess.run([sys.executable, str(RAIZ / "ferramentas" / "verificar.py")],
                               cwd=RAIZ, capture_output=True, text=True)
            if r.returncode != 0:
                return bloquear("Push bloqueado pelo verificador (versionamento.md, seção 8.7):\n" + r.stdout)
        return 0

    if ferramenta in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
        alvo = entrada.get("file_path", "")
        try:
            relativo = Path(alvo).resolve().relative_to(RAIZ).as_posix()
        except ValueError:
            return 0
        eh_escola = (RAIZ / "projeto").is_dir() or (RAIZ / "historico").is_dir()
        if relativo.startswith(".claude/skills/"):
            return bloquear("A pasta .claude/skills é cópia: edite em .agents/skills e rode python3 ferramentas/verificar.py --corrigir-skills.")
        if eh_escola and re.match(r"^\.agents/skills/(" + "|".join(SKILLS_DO_MESTRE) + r")/", relativo):
            return bloquear("As skills do Mestre vêm do template: mudam no template e chegam pelo /atualizar (versionamento.md, seção 8.3).")
        if eh_escola and relativo.startswith(("motor/", "projeto/motor/")):
            return bloquear("O motor da escola não se edita à mão: só pelo /atualizar, copiando do template (versionamento.md, seção 8.3).")
        if eh_escola and re.match(r"^projeto/cursos/[^/]+/registro/(progresso\.md|nivel\.md|modulos/.+\.md)$", relativo):
            return bloquear("Painel, nível e módulos são gerados do estado: grave com ferramentas/escola.py registrar (motor/modelos.md).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
