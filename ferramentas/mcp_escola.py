#!/usr/bin/env python3
"""Servidor MCP local da escola do Mestre Pai Mei (motor/versionamento.md, seção 8.7).

Expõe as operações de sessão do ferramentas/escola.py como ferramentas MCP, para clientes que
aceitam servidor MCP local por stdio (apps de desktop, agentes de terminal, modelos locais).

- Transporte: stdio, JSON-RPC 2.0, uma mensagem por linha. Sem rede, sem porta, sem token.
- Sem estado próprio: cada ferramenta roda o escola.py ou o verificar.py desta escola, que gravam
  em estado/ e geram o Markdown. A fonte continua uma só.
- Só operações de sessão. novo-curso, atualizar, migrar e iniciar ficam de fora: manutenção é
  pelas skills, com o "sim" do discípulo.
- Não faz commit nem push: quem grava no git é o agente, depois do verificador.
- Só a biblioteca padrão do Python.

Configuração no cliente (o formato do arquivo muda de um cliente para outro; confira o dele):
    {"command": "python3", "args": ["<caminho da escola>/ferramentas/mcp_escola.py"]}

Teste rápido no terminal:
    printf '%s\\n' '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | python3 ferramentas/mcp_escola.py
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

FERRAMENTAS = Path(__file__).resolve().parent
VERSOES_PROTOCOLO = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")  # a primeira é a preferida
LIMITE_SAIDA = 20000
TEMPO_MAXIMO = 120

SLUG = r"^[a-z0-9][a-z0-9-]{0,62}$"
MODULO = r"^[A-Za-z0-9][A-Za-z0-9.-]{0,15}$"
TIPO = r"^[a-z0-9][a-z0-9-]{0,29}$"
DATA = r"^\d{4}-\d{2}-\d{2}$"
IDENT = r"^[A-Za-z0-9][A-Za-z0-9.+-]{0,79}$"
TIPOS_REVISAO = r"^D\+\d{1,3}(,D\+\d{1,3})*$"


def texto(padrao: str | None = None, descricao: str = "") -> dict:
    s: dict = {"type": "string", "description": descricao}
    if padrao:
        s["pattern"] = padrao
    return s


# nome -> (descrição, propriedades, obrigatórios, só leitura, argv do escola.py ou do verificar.py)
FERRAMENTAS_MCP: dict[str, dict] = {
    "conferir": {
        "descricao": "Conferência de início de sessão: versão do motor, verificador, espelho, rascunhos pendentes, "
                     "mapa e 'parou em' de cada curso, revisões vencidas e avaliações abertas.",
        "props": {}, "obrig": [], "leitura": True,
    },
    "verificar": {
        "descricao": "Roda o verificador da escola. Antes de qualquer commit ou push, ele precisa passar.",
        "props": {}, "obrig": [], "leitura": True,
    },
    "revisoes_vencidas": {
        "descricao": "Lista as revisões espaçadas vencidas de um curso.",
        "props": {"curso": texto(SLUG, "slug do curso ativo"), "hoje": texto(DATA, "aaaa-mm-dd; padrão: hoje")},
        "obrig": ["curso"], "leitura": True,
    },
    "revisao_agendar": {
        "descricao": "Agenda revisões espaçadas (padrão: D+1, D+7 e D+30) a partir de uma data.",
        "props": {"curso": texto(SLUG, "slug do curso"), "modulo": texto(MODULO, "código do módulo, como M1"),
                  "o_que": texto(None, "o que será revisado"), "base": texto(DATA, "data-base aaaa-mm-dd"),
                  "tipos": texto(TIPOS_REVISAO, "opcional, como D+1,D+7")},
        "obrig": ["curso", "modulo", "o_que", "base"], "leitura": False,
    },
    "revisao_concluir": {
        "descricao": "Marca uma revisão como feita, com o resultado.",
        "props": {"curso": texto(SLUG, "slug do curso"), "id": texto(IDENT, "id da revisão"),
                  "resultado": texto(None, "resultado, como 3/3")},
        "obrig": ["curso", "id", "resultado"], "leitura": False,
    },
    "registrar": {
        "descricao": "Grava o REGISTRO de uma sessão de estudo (roteiro, parou em, sessão, painel, nível, agenda). "
                     "A entrada segue ferramentas/schemas/registrar.schema.json; fora do schema, nada é gravado.",
        "props": {"entrada": {"type": "object", "description": "entrada do registrar (schema registrar)"}},
        "obrig": ["entrada"], "leitura": False,
    },
    "avaliacao_abrir": {
        "descricao": "Abre uma avaliação pré-registrada: guarda o gabarito fora do git e devolve o SHA-256, "
                     "que o Mestre mostra no chat antes da primeira pergunta.",
        "props": {"curso": texto(SLUG, "slug do curso"), "modulo": texto(MODULO, "código do módulo"),
                  "tipo": texto(TIPO, "verificacao, d1, d7, d30, prova, pratica ou exame"),
                  "gabarito": texto(None, "texto integral do gabarito (perguntas, respostas esperadas, rubrica)"),
                  "data": texto(DATA, "aaaa-mm-dd; padrão: hoje")},
        "obrig": ["curso", "modulo", "tipo", "gabarito"], "leitura": False,
    },
    "avaliacao_revelar": {
        "descricao": "Revela uma avaliação: confere o hash do gabarito e grava gabarito, respostas e correção em avaliacoes/.",
        "props": {"curso": texto(SLUG, "slug do curso"), "id": texto(IDENT, "id da avaliação aberta"),
                  "respostas": texto(None, "respostas do discípulo, com a certeza de 1 a 5"),
                  "correcao": texto(None, "correção pela rubrica")},
        "obrig": ["curso", "id", "respostas", "correcao"], "leitura": False,
    },
}


def lista_de_ferramentas() -> list[dict]:
    saida = []
    for nome, f in FERRAMENTAS_MCP.items():
        saida.append({
            "name": nome,
            "description": f["descricao"],
            "inputSchema": {"type": "object", "properties": f["props"], "required": f["obrig"], "additionalProperties": False},
            "annotations": {"readOnlyHint": f["leitura"], "destructiveHint": False, "openWorldHint": False},
        })
    return saida


class ErroParametro(ValueError):
    pass


def validar(nome: str, args: dict) -> None:
    f = FERRAMENTAS_MCP[nome]
    if not isinstance(args, dict):
        raise ErroParametro("arguments precisa ser um objeto")
    sobra = set(args) - set(f["props"])
    if sobra:
        raise ErroParametro(f"parâmetro desconhecido: {', '.join(sorted(sobra))}")
    for chave in f["obrig"]:
        if chave not in args:
            raise ErroParametro(f"falta o parâmetro {chave}")
    for chave, valor in args.items():
        esquema = f["props"][chave]
        if esquema["type"] == "object":
            if not isinstance(valor, dict):
                raise ErroParametro(f"{chave} precisa ser um objeto")
            continue
        if not isinstance(valor, str) or not valor.strip():
            raise ErroParametro(f"{chave} precisa ser um texto não vazio")
        if "pattern" in esquema and not re.match(esquema["pattern"], valor):
            raise ErroParametro(f"{chave} fora do formato {esquema['pattern']}")


def versao(raiz: Path) -> str:
    for arq, rx in ((raiz / "projeto" / "escola" / "instrucoes.md", r"Motor (v\d+\.\d+\.\d+)"),
                    (raiz / "CHANGELOG.md", r"^\| (v\d+\.\d+\.\d+) \|")):
        if arq.exists():
            m = re.search(rx, arq.read_text(encoding="utf-8"), re.M)
            if m:
                return m.group(1)
    return "desconhecida"


class Servidor:
    def __init__(self, raiz: Path) -> None:
        self.raiz = raiz

    # ----------------------------------------------------------- execução
    def rodar(self, script: str, argv: list[str], entrada: str | None = None) -> tuple[str, bool]:
        cmd = [sys.executable, str(self.raiz / "ferramentas" / script), *argv]
        try:
            r = subprocess.run(cmd, cwd=self.raiz, input=entrada, capture_output=True, text=True, timeout=TEMPO_MAXIMO)
        except subprocess.TimeoutExpired:
            return f"{script} passou de {TEMPO_MAXIMO} s e foi interrompido.", True
        saida = (r.stdout + ("\n" + r.stderr if r.stderr.strip() else "")).strip()
        if len(saida) > LIMITE_SAIDA:
            saida = saida[:LIMITE_SAIDA] + "\n[saída cortada]"
        return saida or "(sem saída)", r.returncode != 0

    def chamar(self, nome: str, a: dict) -> tuple[str, bool]:
        validar(nome, a)
        if nome == "conferir":
            return self.rodar("escola.py", ["conferir"])
        if nome == "verificar":
            return self.rodar("verificar.py", [])
        if nome == "revisoes_vencidas":
            return self.rodar("escola.py", ["revisao", "vencidas", "--curso", a["curso"]] + (["--hoje", a["hoje"]] if "hoje" in a else []))
        if nome == "revisao_agendar":
            argv = ["revisao", "agendar", "--curso", a["curso"], "--modulo", a["modulo"], "--o-que", a["o_que"], "--base", a["base"]]
            return self.rodar("escola.py", argv + (["--tipos", a["tipos"]] if "tipos" in a else []))
        if nome == "revisao_concluir":
            return self.rodar("escola.py", ["revisao", "concluir", "--curso", a["curso"], "--id", a["id"], "--resultado", a["resultado"]])
        if nome == "registrar":
            return self.rodar("escola.py", ["registrar", "--entrada", "-"], entrada=json.dumps(a["entrada"], ensure_ascii=False))
        with tempfile.TemporaryDirectory(prefix="mcp-escola-") as tmp:  # fora do repositório
            pasta = Path(tmp)
            if nome == "avaliacao_abrir":
                (pasta / "gabarito.md").write_text(a["gabarito"], encoding="utf-8")
                argv = ["avaliacao", "abrir", "--curso", a["curso"], "--modulo", a["modulo"], "--tipo", a["tipo"],
                        "--gabarito", str(pasta / "gabarito.md")]
                return self.rodar("escola.py", argv + (["--data", a["data"]] if "data" in a else []))
            if nome == "avaliacao_revelar":
                (pasta / "respostas.md").write_text(a["respostas"], encoding="utf-8")
                (pasta / "correcao.md").write_text(a["correcao"], encoding="utf-8")
                return self.rodar("escola.py", ["avaliacao", "revelar", "--curso", a["curso"], "--id", a["id"],
                                                "--respostas", str(pasta / "respostas.md"), "--correcao", str(pasta / "correcao.md")])
        raise ErroParametro(f"ferramenta desconhecida: {nome}")

    # ----------------------------------------------------------- protocolo
    def tratar(self, msg: object) -> dict | None:
        if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0" or not isinstance(msg.get("method"), str):
            return erro(msg.get("id") if isinstance(msg, dict) else None, -32600, "requisição JSON-RPC inválida")
        ident, metodo, params = msg.get("id"), msg["method"], msg.get("params") or {}
        if "id" not in msg:  # notificação: nunca responde
            return None
        if metodo == "initialize":
            pedida = params.get("protocolVersion") if isinstance(params, dict) else None
            return ok(ident, {
                "protocolVersion": pedida if pedida in VERSOES_PROTOCOLO else VERSOES_PROTOCOLO[0],
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": "escola-mestre-pai-mei", "version": versao(self.raiz)},
                "instructions": "Ferramentas da escola do Mestre Pai Mei. O Mestre decide; o script grava. "
                                "Siga o AGENTS.md da escola. Diga 'gravei' só com a saída da ferramenta à vista.",
            })
        if metodo == "ping":
            return ok(ident, {})
        if metodo == "tools/list":
            return ok(ident, {"tools": lista_de_ferramentas()})
        if metodo == "tools/call":
            nome = params.get("name") if isinstance(params, dict) else None
            if nome not in FERRAMENTAS_MCP:
                return erro(ident, -32602, f"ferramenta desconhecida: {nome}")
            try:
                saida, falhou = self.chamar(nome, params.get("arguments") or {})
            except ErroParametro as e:
                return erro(ident, -32602, str(e))
            return ok(ident, {"content": [{"type": "text", "text": saida}], "isError": falhou})
        return erro(ident, -32601, f"método não suportado: {metodo}")


def ok(ident: object, resultado: dict) -> dict:
    return {"jsonrpc": "2.0", "id": ident, "result": resultado}


def erro(ident: object, codigo: int, mensagem: str) -> dict:
    return {"jsonrpc": "2.0", "id": ident, "error": {"code": codigo, "message": mensagem}}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--escola", help="raiz da escola (padrão: a pasta acima de ferramentas/)")
    args = ap.parse_args()
    servidor = Servidor(Path(args.escola).resolve() if args.escola else FERRAMENTAS.parent)
    for linha in sys.stdin:
        if not linha.strip():
            continue
        try:
            msg = json.loads(linha)
        except json.JSONDecodeError:
            resposta: object = erro(None, -32700, "JSON inválido")
        else:
            if isinstance(msg, list):  # lote (versões antigas do protocolo)
                resposta = [r for r in (servidor.tratar(m) for m in msg) if r is not None] or None
            else:
                resposta = servidor.tratar(msg)
        if resposta is not None:
            sys.stdout.write(json.dumps(resposta, ensure_ascii=False) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
