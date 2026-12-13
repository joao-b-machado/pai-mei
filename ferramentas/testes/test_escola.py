"""Testes das ferramentas da escola: rodam no CI do template e de cada escola.

Montam uma escola sintética numa pasta temporária (só dados fictícios), com uma cópia
das ferramentas e do motor, e exercitam o ciclo inteiro pelo escola.py e pelo verificar.py.
    python3 -m unittest discover -s ferramentas/testes
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

FERRAMENTAS = Path(__file__).resolve().parent.parent
TEMPLATE = FERRAMENTAS.parent


def rodar(escola: Path, *args: str, entrada: str | None = None) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(escola / "ferramentas" / args[0]), *args[1:]], cwd=escola,
                          input=entrada, capture_output=True, text=True)


def copiar_casca(e: Path) -> None:
    """Skills (fonte e cópia) e as regras do repositório para qualquer agente (v0.5.0)."""
    shutil.copytree(TEMPLATE / ".claude", e / ".claude")
    if (TEMPLATE / ".agents").is_dir():
        shutil.copytree(TEMPLATE / ".agents", e / ".agents")
    else:  # escola anterior à v0.5.0 rodando estes testes: a fonte nasce da cópia
        shutil.copytree(TEMPLATE / ".claude" / "skills", e / ".agents" / "skills")


def mcp(escola: Path, *mensagens: dict) -> list[dict]:
    linhas = "".join(json.dumps(m) + "\n" for m in mensagens)
    r = rodar(escola, "mcp_escola.py", entrada=linhas)
    return [json.loads(l) for l in r.stdout.splitlines() if l.strip()]


class EscolaSintetica(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.escola = self.tmp / "templo-de-treinamento-lotus-branco"
        e = self.escola
        shutil.copytree(FERRAMENTAS, e / "ferramentas", ignore=shutil.ignore_patterns("__pycache__"))
        copiar_casca(e)
        (e / "AGENTS.md").write_text("# Regras para agentes de IA neste repositório\n\nEscola de teste.\n", encoding="utf-8")
        (e / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
        motor = TEMPLATE / "motor" if (TEMPLATE / "motor").is_dir() else TEMPLATE / "projeto" / "motor"
        shutil.copytree(motor, e / "projeto" / "motor")
        (e / "projeto" / "escola").mkdir(parents=True)
        (e / "projeto" / "escola" / "instrucoes.md").write_text(
            "# Escola do Mestre Pai Mei — instruções do projeto\n\n> **Status: NORMA (cópia oficial).** Roteador v1.5, 01/01/2030. Motor v0.3.0.\n\n## 1. Quem você é\nTeste.\n",
            encoding="utf-8")
        for a in ("discipulo.md", "cursos.md"):
            (e / "projeto" / "escola" / a).write_text(f"# {a}\n\n> **Status: REGISTRO.** Teste.\n", encoding="utf-8")
        curso = e / "projeto" / "cursos" / "violao" / "curso"
        curso.mkdir(parents=True)
        for a in ("instrucoes.md", "grade.md", "praticas.md"):
            (curso / a).write_text(f"# {a}\n\n> **Status: NORMA.** Regras v1.0, 01/01/2030.\n", encoding="utf-8")
        subprocess.run(["git", "init", "-q"], cwd=e, check=True)
        r = rodar(e, "escola.py", "iniciar", "--curso", "violao", "--titulo", "Violão do zero (fictício)",
                  "--trilhas", "Técnica de mão direita|Técnica;Harmonia básica|Harmonia",
                  "--modulos", "M1 Postura;M2 Acordes", "--data", "2030-01-01")
        self.assertEqual(r.returncode, 0, r.stderr)

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)

    def registro(self, **extra) -> dict:
        base = {
            "curso": "violao", "data": "2030-01-02", "modulo": "M1",
            "novo_modulo": {"arquivo": "M1-postura", "titulo": "M1 — Postura", "epigrafe": "Costas retas, dedos soltos.",
                            "status": "Módulo: em andamento. Início: 02/01/2030. Tentativas de gate: 0.",
                            "passos": [{"texto": "Postura sentada", "rotulo": "postura"},
                                       {"texto": "Afinação", "rotulo": "afinação"}]},
            "passos": [{"passo": 1, "estado": "✅"}, {"passo": 2, "estado": "▶️"}],
            "parou_em": "passo 2, depois do pré-teste",
            "sessao": {"titulo": "02/01/2030 — aula 1", "linhas": ["- Postura vista; pré-teste de afinação."]},
            "painel": {"palavra_do_mestre": "Corda frouxa, som torto.", "proxima_acao": "/aula: afinação."},
            "registro": {"titulo": "REGISTRO 02/01/2030 — aula 1", "linhas": ["- M1, passos 1 e 2.", "- Carga: certa."]},
            "revisoes": [{"o_que": "M1 postura", "base": "2030-01-02"}],
        }
        base.update(extra)
        return base

    # ------------------------------------------------------------------ testes

    def test_iniciar_gera_painel_e_verificador_passa(self) -> None:
        painel = (self.escola / "projeto/cursos/violao/registro/progresso.md").read_text(encoding="utf-8")
        self.assertIn("Técnica 0 · Harmonia 0 (Pequeno gafanhoto)", painel)
        self.assertIn("⬜ ainda não começou", painel)
        r = rodar(self.escola, "verificar.py")
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_registrar_atualiza_estado_painel_e_agenda(self) -> None:
        r = rodar(self.escola, "escola.py", "registrar", "--entrada", "-", entrada=json.dumps(self.registro()))
        self.assertEqual(r.returncode, 0, r.stderr)
        painel = (self.escola / "projeto/cursos/violao/registro/progresso.md").read_text(encoding="utf-8")
        self.assertIn("✅ 1 postura · ▶️ 2 afinação → [M1](modulos/M1-postura.md)", painel)
        self.assertIn("| 03/01/2030 | M1 postura — D+1 |", painel)
        self.assertIn("**Palavra do Mestre:** Corda frouxa, som torto.", painel)
        mod = (self.escola / "projeto/cursos/violao/registro/modulos/M1-postura.md").read_text(encoding="utf-8")
        self.assertIn("*Costas retas, dedos soltos.*", mod)
        self.assertIn("Parou em: passo 2, depois do pré-teste", mod)
        self.assertEqual(rodar(self.escola, "verificar.py").returncode, 0)

    def test_palavra_repetida_e_recusada(self) -> None:
        rodar(self.escola, "escola.py", "registrar", "--entrada", "-", entrada=json.dumps(self.registro()))
        segundo = self.registro(data="2030-01-03", revisoes=[])
        del segundo["novo_modulo"]
        r = rodar(self.escola, "escola.py", "registrar", "--entrada", "-", entrada=json.dumps(segundo))
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("Palavra do Mestre", r.stderr)

    def test_painel_guarda_so_tres_registros(self) -> None:
        rodar(self.escola, "escola.py", "registrar", "--entrada", "-", entrada=json.dumps(self.registro()))
        for i in range(4):
            ent = self.registro(data=f"2030-01-1{i}", revisoes=[],
                                painel={"palavra_do_mestre": f"Frase {i}", "proxima_acao": "segue"},
                                registro={"titulo": f"REGISTRO 1{i}/01/2030", "linhas": ["- ok"]})
            del ent["novo_modulo"]
            r = rodar(self.escola, "escola.py", "registrar", "--entrada", "-", entrada=json.dumps(ent))
            self.assertEqual(r.returncode, 0, r.stderr)
        curso = json.loads((self.escola / "estado/violao/curso.json").read_text(encoding="utf-8"))
        self.assertEqual([x["titulo"] for x in curso["registros"]],
                         ["REGISTRO 11/01/2030", "REGISTRO 12/01/2030", "REGISTRO 13/01/2030"])

    def test_edicao_a_mao_no_gerado_e_barrada(self) -> None:
        p = self.escola / "projeto/cursos/violao/registro/progresso.md"
        p.write_text(p.read_text(encoding="utf-8") + "\nlinha à mão\n", encoding="utf-8")
        r = rodar(self.escola, "verificar.py")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("[gerado]", r.stdout)

    def test_entrada_fora_do_schema_nao_grava_nada(self) -> None:
        antes = (self.escola / "estado/violao/curso.json").read_text(encoding="utf-8")
        ruim = self.registro()
        del ruim["painel"]
        r = rodar(self.escola, "escola.py", "registrar", "--entrada", "-", entrada=json.dumps(ruim))
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(antes, (self.escola / "estado/violao/curso.json").read_text(encoding="utf-8"))

    def test_avaliacao_abrir_e_revelar_confere_hash(self) -> None:
        rodar(self.escola, "escola.py", "registrar", "--entrada", "-", entrada=json.dumps(self.registro()))
        gab = self.tmp / "gab.md"
        gab.write_text("# Gabarito\n\n## Q1\nPergunta: que corda é a mais grave?\nResposta esperada: a sexta\n", encoding="utf-8")
        r = rodar(self.escola, "escola.py", "avaliacao", "abrir", "--curso", "violao", "--modulo", "M1",
                  "--tipo", "verificacao", "--gabarito", str(gab), "--data", "2030-01-02")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("SHA-256 do gabarito:", r.stdout)
        aberta = self.escola / ".avaliacao-aberta/m1-2030-01-02-verificacao/gabarito.md"
        self.assertIn("nonce: ", aberta.read_text(encoding="utf-8"))
        resp, corr = self.tmp / "resp.md", self.tmp / "corr.md"
        resp.write_text("## Q1\nCerteza: 4\nResposta: a sexta\n", encoding="utf-8")
        corr.write_text("| Item | Nota |\n|---|---|\n| Q1 | 1 |\n", encoding="utf-8")
        r = rodar(self.escola, "escola.py", "avaliacao", "revelar", "--curso", "violao",
                  "--id", "m1-2030-01-02-verificacao", "--respostas", str(resp), "--correcao", str(corr))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((self.escola / "avaliacoes/violao/m1/2030-01-02-verificacao/gabarito.md").exists())
        self.assertEqual(rodar(self.escola, "verificar.py").returncode, 0)

    def test_gabarito_alterado_depois_de_aberto_e_recusado(self) -> None:
        rodar(self.escola, "escola.py", "registrar", "--entrada", "-", entrada=json.dumps(self.registro()))
        gab = self.tmp / "gab.md"
        gab.write_text("# Gabarito\nResposta: a sexta\n", encoding="utf-8")
        rodar(self.escola, "escola.py", "avaliacao", "abrir", "--curso", "violao", "--modulo", "M1",
              "--tipo", "prova", "--gabarito", str(gab), "--data", "2030-01-02")
        aberta = self.escola / ".avaliacao-aberta/m1-2030-01-02-prova/gabarito.md"
        aberta.write_text(aberta.read_text(encoding="utf-8").replace("a sexta", "a primeira"), encoding="utf-8")
        resp = self.tmp / "r.md"
        resp.write_text("x\n", encoding="utf-8")
        r = rodar(self.escola, "escola.py", "avaliacao", "revelar", "--curso", "violao", "--id", "m1-2030-01-02-prova",
                  "--respostas", str(resp), "--correcao", str(resp))
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("não bate", r.stderr)

    def test_revisao_vencida_e_concluida(self) -> None:
        rodar(self.escola, "escola.py", "registrar", "--entrada", "-", entrada=json.dumps(self.registro()))
        r = rodar(self.escola, "escola.py", "revisao", "vencidas", "--curso", "violao", "--hoje", "2030-01-10")
        self.assertIn("M1-D+1-2030-01-02", r.stdout)
        self.assertIn("M1-D+7-2030-01-02", r.stdout)
        rodar(self.escola, "escola.py", "revisao", "concluir", "--curso", "violao", "--id", "M1-D+1-2030-01-02",
              "--resultado", "3/3")
        mod = (self.escola / "projeto/cursos/violao/registro/modulos/M1-postura.md").read_text(encoding="utf-8")
        self.assertIn("- D+1 (03/01/2030): feita — 3/3", mod)

    def test_registrar_atualiza_nivel(self) -> None:
        ent = self.registro(nivel=[{"secao": "Técnica", "nivel": 1, "nome_nivel": "Gafanhoto", "desde": "02/01/2030"}])
        r = rodar(self.escola, "escola.py", "registrar", "--entrada", "-", entrada=json.dumps(ent))
        self.assertEqual(r.returncode, 0, r.stderr)
        painel = (self.escola / "projeto/cursos/violao/registro/progresso.md").read_text(encoding="utf-8")
        self.assertIn("Técnica 1 (Gafanhoto) · Harmonia 0 (Pequeno gafanhoto)", painel)
        nivel = (self.escola / "projeto/cursos/violao/registro/nivel.md").read_text(encoding="utf-8")
        self.assertIn("## Técnica de mão direita — Nível 1, Gafanhoto (desde 02/01/2030)", nivel)

    def test_citacao_de_secao_inexistente_e_barrada(self) -> None:
        praticas = self.escola / "projeto" / "cursos" / "violao" / "curso" / "praticas.md"
        base = praticas.read_text(encoding="utf-8")
        praticas.write_text(base + "\nO espelho segue o motor (motor/versionamento.md, seção 9.7).\n", encoding="utf-8")
        subprocess.run(["git", "add", "-A"], cwd=self.escola, check=True)
        r = rodar(self.escola, "verificar.py")
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("[referencia]", r.stdout)
        self.assertIn("seção 9.7", r.stdout)
        praticas.write_text(base + "\nO espelho segue o motor (motor/versionamento.md, seções 8.6 e 8.7).\n", encoding="utf-8")
        r = rodar(self.escola, "verificar.py")
        self.assertNotIn("[referencia]", r.stdout)

    def test_migracao_reproduz_o_markdown(self) -> None:
        """Markdown no formato antigo (antes da v0.3.0) vira estado e volta idêntico."""
        rodar(self.escola, "escola.py", "registrar", "--entrada", "-", entrada=json.dumps(self.registro()))
        reg = self.escola / "projeto/cursos/violao/registro"
        originais = {p: p.read_text(encoding="utf-8") for p in reg.rglob("*.md")}
        for p, t in originais.items():  # tira o aviso de gerado: é o formato de antes
            p.write_text("\n".join(l for l in t.split("\n") if "Gerado de estado/" not in l), encoding="utf-8")
        shutil.rmtree(self.escola / "estado")
        r = rodar(self.escola, "escola.py", "migrar", "--curso", "violao")
        self.assertEqual(r.returncode, 0, r.stderr)
        for p, t in originais.items():
            self.assertEqual(p.read_text(encoding="utf-8"), t, p.name)

    # ------------------------------------------------------------ v0.5.0

    def test_gravacao_atomica_nao_deixa_temporario(self) -> None:
        rodar(self.escola, "escola.py", "registrar", "--entrada", "-", entrada=json.dumps(self.registro()))
        self.assertEqual([p.name for p in (self.escola / "estado").rglob("*.tmp")], [])

    def test_skills_copia_divergente_e_barrada_e_corrigida(self) -> None:
        copia = self.escola / ".claude/skills/conferir-escola/SKILL.md"
        copia.write_text(copia.read_text(encoding="utf-8") + "\nlinha só no Claude\n", encoding="utf-8")
        r = rodar(self.escola, "verificar.py")
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("[skills]", r.stdout)
        self.assertEqual(rodar(self.escola, "verificar.py", "--corrigir-skills").returncode, 0)
        self.assertEqual(rodar(self.escola, "verificar.py").returncode, 0)

    def test_skill_fora_da_especificacao_e_barrada(self) -> None:
        sk = self.escola / ".agents/skills/minha-skill/SKILL.md"
        sk.parent.mkdir(parents=True)
        sk.write_text("---\nname: Minha_Skill\ndescription: Teste.\n---\n\nCorpo.\n", encoding="utf-8")
        rodar(self.escola, "verificar.py", "--corrigir-skills")
        r = rodar(self.escola, "verificar.py")
        self.assertIn("diferente da pasta", r.stdout)

    def test_claude_md_sem_import_e_barrado(self) -> None:
        (self.escola / "CLAUDE.md").write_text("# Regras do Claude\n\nTudo aqui.\n", encoding="utf-8")
        r = rodar(self.escola, "verificar.py")
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("[agentes] CLAUDE.md", r.stdout)
        (self.escola / "AGENTS.md").unlink()
        self.assertIn("[agentes] AGENTS.md", rodar(self.escola, "verificar.py").stdout)

    def test_conferir_lista_rascunho_de_outra_ia(self) -> None:
        (self.escola / "rascunhos").mkdir()
        (self.escola / "rascunhos" / "violao-2030-01-02.json").write_text(json.dumps(self.registro()), encoding="utf-8")
        r = rodar(self.escola, "escola.py", "conferir", "--hoje", "2030-01-02")
        self.assertIn("Rascunho pendente (sessão sem terminal): rascunhos/violao-2030-01-02.json", r.stdout)

    def test_mcp_lista_registra_e_recusa_parametro_fora_do_formato(self) -> None:
        resp = mcp(self.escola,
                   {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}}},
                   {"jsonrpc": "2.0", "method": "notifications/initialized"},
                   {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
                   {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "registrar", "arguments": {"entrada": self.registro()}}},
                   {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "revisoes_vencidas", "arguments": {"curso": "../violao"}}},
                   {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "novo-curso", "arguments": {}}})
        self.assertEqual([m["id"] for m in resp], [1, 2, 3, 4, 5])  # notificação não tem resposta
        self.assertEqual(resp[0]["result"]["protocolVersion"], "2025-06-18")
        nomes = [f["name"] for f in resp[1]["result"]["tools"]]
        self.assertIn("registrar", nomes)
        self.assertNotIn("atualizar", nomes)  # manutenção fica com as skills
        self.assertFalse(resp[2]["result"]["isError"], resp[2]["result"]["content"][0]["text"])
        painel = (self.escola / "projeto/cursos/violao/registro/progresso.md").read_text(encoding="utf-8")
        self.assertIn("**Palavra do Mestre:** Corda frouxa, som torto.", painel)
        self.assertEqual(resp[3]["error"]["code"], -32602)
        self.assertEqual(resp[4]["error"]["code"], -32602)

    def test_mcp_avaliacao_abre_e_revela_com_hash(self) -> None:
        rodar(self.escola, "escola.py", "registrar", "--entrada", "-", entrada=json.dumps(self.registro()))
        abrir = {"curso": "violao", "modulo": "M1", "tipo": "verificacao", "data": "2030-01-02",
                 "gabarito": "# Gabarito\n\n## Q1\nResposta esperada: a sexta\n"}
        r1 = mcp(self.escola, {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "avaliacao_abrir", "arguments": abrir}})
        self.assertIn("SHA-256 do gabarito:", r1[0]["result"]["content"][0]["text"])
        revelar = {"curso": "violao", "id": "m1-2030-01-02-verificacao", "respostas": "## Q1\nCerteza: 4\nResposta: a sexta\n",
                   "correcao": "| Item | Nota |\n|---|---|\n| Q1 | 1 |\n"}
        r2 = mcp(self.escola, {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "avaliacao_revelar", "arguments": revelar}})
        self.assertFalse(r2[0]["result"]["isError"], r2[0]["result"]["content"][0]["text"])
        self.assertTrue((self.escola / "avaliacoes/violao/m1/2030-01-02-verificacao/gabarito.md").exists())

    def test_atualizar_converte_claude_md_em_agents_md(self) -> None:
        if not ((TEMPLATE / "CHANGELOG.md").exists() and (TEMPLATE / "cartucho" / "escola" / "CLAUDE.md").exists()):
            self.skipTest("só no template: a escola não é template de si mesma")
        e = self.escola
        (e / "AGENTS.md").unlink()
        (e / "CLAUDE.md").write_text(
            "# Regras para o Claude neste repositório\n\nRepositório privado da escola de teste.\n\n"
            "- Comandos de manutenção seguem as skills de `.claude/skills/`.\n"
            "- **Segurança** (motor/seguranca.md):\n  - nada de dados do trabalho;\n  - nada de dados pessoais reais.\n"
            "- Regra própria: aulas curtas.\n", encoding="utf-8")
        r = rodar(e, "escola.py", "atualizar", "--template", str(TEMPLATE))
        self.assertIn("novo: AGENTS.md", r.stdout)
        self.assertFalse((e / "AGENTS.md").exists())  # simulação não grava
        r = rodar(e, "escola.py", "atualizar", "--template", str(TEMPLATE), "--aplicar")
        ag = (e / "AGENTS.md").read_text(encoding="utf-8")
        self.assertTrue(ag.startswith("# Regras para agentes de IA neste repositório"))
        self.assertIn("valem para qualquer agente", ag)
        self.assertIn("`.agents/skills/` (cópia em `.claude/skills/`", ag)
        self.assertIn("Regra própria: aulas curtas.", ag)
        self.assertIn("nunca se liga a conta, organização ou agente do trabalho", ag)
        self.assertIn("@AGENTS.md", (e / "CLAUDE.md").read_text(encoding="utf-8").splitlines())


def plano(slug: str = "xadrez", **extra) -> dict:
    """Plano de curso fictício, com o conteúdo que o Mestre escreveria seguindo o cartucho."""
    p = {
        "curso": slug, "titulo": "Xadrez para iniciantes (fictício)", "perfil": "iniciante", "data": "2030-02-01",
        "trilhas": [{"nome": "Táticas", "curto": "Táticas"}],
        "modulos": ["M1 Movimentos", "M2 Mates básicos"], "modulo_atual": "M1 — Movimentos",
        "palavra_do_mestre": "O peão que avança sem olhar vira jantar.",
        "documentos": {
            "instrucoes": "# Xadrez — regras do curso\n\n> **Status: NORMA.** Regras v1.0, 01/02/2030.\n\n## 1. O discípulo neste curso\nIniciante.\n\n## 2. Missão\nJogar partidas completas.\n\n## 4. Regras do curso\nNenhuma extra.\n\n## 5. Mapa do curso\n| Documento | Status | Conteúdo |\n|---|---|---|\n\n## 6. Comandos extras\nNenhum.\n",
            "grade": "# Grade — Xadrez\n\n> **Status: NORMA.** Grade v1.0, 01/02/2030.\n\n## Mapa\nM1, M2.\n\n## O que atravessa a grade\nCalcular antes de mover.\n",
            "praticas": "# Práticas e gates — Xadrez\n\n> **Status: NORMA.** 01/02/2030.\n\n## Práticas usadas\nKata.\n\n## Gate de módulo\nProva 8/10.\n\n## Comandos extras\nNenhum.\n",
            "biblioteca": "# Biblioteca — Xadrez\n\n> **Status: NORMA.** 01/02/2030.\n\n## Livros\n—\n\n## Artigos\n—\n\n## Documentação e guias\n—\n",
            "criterios_de_nivel": "# Critérios de nível — Xadrez\n\n> **Status: NORMA.** 01/02/2030.\n\n## Trilha: Táticas\nNível 1: gate M1.\n",
        },
    }
    p.update(extra)
    return p


DISCIPULO = ("# Perfil do discípulo\n\n> **Status: REGISTRO.** Atualizado em 01/02/2030.\n\n## Quem é\nFictício.\n\n## Ambiente\nNotebook.\n\n"
             "## Tempo\n3 h por semana.\n\n## Fontes\nLivros.\n\n## Restrições\nNenhuma.\n\n## Perfil por área\n| Área | Perfil | Evidência |\n|---|---|---|\n")


class NovoCurso(unittest.TestCase):
    """Escola recém-criada pelo template, sem nenhum curso."""

    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        e = self.escola = self.tmp / "templo-de-treinamento-lotus-branco"
        shutil.copytree(FERRAMENTAS, e / "ferramentas", ignore=shutil.ignore_patterns("__pycache__"))
        copiar_casca(e)
        # roda tanto no template quanto numa escola antiga (motor em projeto/motor, sem CHANGELOG na raiz)
        motor = TEMPLATE / "motor" if (TEMPLATE / "motor").is_dir() else TEMPLATE / "projeto" / "motor"
        shutil.copytree(motor, e / "motor")
        shutil.copytree(TEMPLATE / "cartucho", e / "cartucho")
        shutil.copyfile(TEMPLATE / "criar-curso.md", e / "criar-curso.md")
        (e / "CHANGELOG.md").write_text("| Versão | Data | Mudança |\n|---|---|---|\n| v0.4.0 | 01/02/2030 | Teste. **Compatibilidade: total** |\n",
                                        encoding="utf-8")
        subprocess.run(["git", "init", "-q"], cwd=e, check=True)

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)

    def novo(self, pl: dict) -> subprocess.CompletedProcess:
        arq = self.tmp / f"{pl['curso']}.json"
        arq.write_text(json.dumps(pl), encoding="utf-8")
        return rodar(self.escola, "escola.py", "novo-curso", "--plano", str(arq))

    def test_primeira_vez_cria_escola_curso_e_instrucoes_para_colar(self) -> None:
        r = self.novo(plano(escola={"discipulo": DISCIPULO, "idioma": "português do Brasil",
                                    "regras_globais": ["Nunca usar a conta do trabalho."]}))
        self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
        e = self.escola
        roteador = (e / "projeto/escola/instrucoes.md").read_text(encoding="utf-8")
        self.assertNotIn("{{", roteador)
        self.assertIn("Proposta, aguardando colagem", roteador)
        colar = (e / ".saida/instrucoes-do-projeto.txt").read_text(encoding="utf-8")
        self.assertTrue(colar.startswith("# Escola do Mestre Pai Mei"))
        self.assertNotIn("Status: NORMA", colar)
        self.assertIn("| xadrez | Xadrez para iniciantes (fictício) | em andamento | iniciante | M1 |",
                      (e / "projeto/escola/cursos.md").read_text(encoding="utf-8"))
        self.assertIn("Versao: xadrez-grade-v1.0", (e / "historico/xadrez/mudancas.md").read_text(encoding="utf-8"))
        painel = (e / "projeto/cursos/xadrez/registro/progresso.md").read_text(encoding="utf-8")
        self.assertIn("- **Módulo atual:** M1 — Movimentos", painel)
        if (TEMPLATE / "cartucho" / "escola" / "AGENTS.md").exists():  # v0.5.0
            ag = (e / "AGENTS.md").read_text(encoding="utf-8")
            self.assertNotIn("{{idioma}}", ag)
            self.assertIn("- Responda em português do Brasil.", ag)
            self.assertIn("- Nunca usar a conta do trabalho.", ag)
            self.assertIn("@AGENTS.md", (e / "CLAUDE.md").read_text(encoding="utf-8").splitlines())
        self.assertEqual(rodar(e, "verificar.py").returncode, 0, rodar(e, "verificar.py").stdout)

    def test_segundo_curso_acrescenta_linha_e_slug_repetido_e_recusado(self) -> None:
        self.novo(plano(escola={"discipulo": DISCIPULO, "idioma": "português do Brasil"}))
        r = self.novo(plano("damas", titulo="Damas (fictício)", trilhas=[], documentos={
            k: v for k, v in plano()["documentos"].items() if k != "criterios_de_nivel"}))
        self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
        indice = (self.escola / "projeto/escola/cursos.md").read_text(encoding="utf-8")
        self.assertIn("| xadrez |", indice)
        self.assertIn("| damas |", indice)
        self.assertIn("curso sem nível", (self.escola / "projeto/cursos/damas/registro/progresso.md").read_text(encoding="utf-8"))
        r = self.novo(plano())
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("nunca sobrescreve", r.stderr)

    def test_documento_com_marcador_ou_sem_secao_e_recusado(self) -> None:
        ruim = plano(escola={"discipulo": DISCIPULO, "idioma": "português do Brasil"})
        ruim["documentos"]["grade"] = "# Grade — Xadrez\n\n> **Status: NORMA.** Grade v1.0.\n\n## Mapa\n{{módulos}}\n"
        r = self.novo(ruim)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("marcador", r.stderr)
        self.assertIn("O que atravessa a grade", r.stderr)
        self.assertFalse((self.escola / "projeto").exists())


if __name__ == "__main__":
    unittest.main()
