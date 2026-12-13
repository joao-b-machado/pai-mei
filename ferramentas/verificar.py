#!/usr/bin/env python3
"""Verificador da escola do Mestre Pai Mei (motor/versionamento.md, seção 8.7).

Confere, por código, as regras que o Mestre antes conferia de memória.
Roda no CI (GitHub Actions), no hook de pre-push e no hook do Claude Code.
Só usa a biblioteca padrão do Python 3: nada para instalar.

Uso:
    python3 ferramentas/verificar.py               # confere o repositório
    python3 ferramentas/verificar.py --base <sha>  # também as regras de mudança (PR ou push)
    python3 ferramentas/verificar.py --instalar    # liga o hook de pre-push neste clone
    python3 ferramentas/verificar.py --corrigir-skills  # refaz a cópia .claude/skills a partir de .agents/skills

Saída: 0 se tudo passou, 1 se alguma checagem falhou.
Exceção a uma checagem só com o "sim" do discípulo, no arquivo .verificar-excecoes
(uma por linha: <checagem> <caminho ou glob> | <motivo> | <dd/mm/aaaa>).
"""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- utilidades


class Resultado:
    def __init__(self) -> None:
        self.falhas: list[tuple[str, str, str]] = []
        self.avisos: list[tuple[str, str, str]] = []
        self.feitas: list[str] = []
        self.excecoes = ler_excecoes()

    def falha(self, checagem: str, caminho: str, msg: str) -> None:
        for chk, glob, motivo in self.excecoes:
            if chk == checagem and fnmatch.fnmatch(caminho, glob):
                self.avisos.append((checagem, caminho, f"exceção aprovada: {motivo}"))
                return
        self.falhas.append((checagem, caminho, msg))

    def aviso(self, checagem: str, caminho: str, msg: str) -> None:
        self.avisos.append((checagem, caminho, msg))


def ler_excecoes() -> list[tuple[str, str, str]]:
    arq = RAIZ / ".verificar-excecoes"
    if not arq.exists():
        return []
    saida = []
    for linha in arq.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()
        if not linha or linha.startswith("#"):
            continue
        partes = [p.strip() for p in linha.split("|")]
        cabeca = partes[0].split()
        if len(cabeca) != 2 or len(partes) < 3:
            continue  # linha malformada não vale como exceção
        saida.append((cabeca[0], cabeca[1], partes[1]))
    return saida


def rel(p: Path) -> str:
    return p.relative_to(RAIZ).as_posix()


def git(*args: str) -> str | None:
    try:
        r = subprocess.run(["git", *args], cwd=RAIZ, capture_output=True, text=True, check=True)
        return r.stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def arquivos_versionados() -> list[Path]:
    saida = git("ls-files", "-z")
    if saida is None:
        return [p for p in RAIZ.rglob("*") if p.is_file() and ".git" not in p.parts]
    return [RAIZ / n for n in saida.split("\0") if n]


def ler(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8")
    except (UnicodeDecodeError, FileNotFoundError):
        return ""


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ------------------------------------------------------------------ layout


def eh_template() -> bool:
    """O template é o repositório pai-mei; toda escola nasce dele com outro nome."""
    url = (git("config", "--get", "remote.origin.url") or "").strip().rstrip("/")
    if url:
        return url.removesuffix(".git").rsplit("/", 1)[-1] == "pai-mei"
    return (RAIZ / "VERSOES.md").exists() and not (RAIZ / "projeto").is_dir() and not (RAIZ / "historico").is_dir()


def dir_motor() -> Path:
    # escolas anteriores à v0.2.8 guardam o motor em projeto/motor/
    return RAIZ / "projeto" / "motor" if (RAIZ / "projeto" / "motor").is_dir() else RAIZ / "motor"


FONTE_SKILLS = RAIZ / ".agents" / "skills"   # padrão aberto Agent Skills (Codex, Gemini CLI, Devin, Copilot)
COPIA_SKILLS = RAIZ / ".claude" / "skills"   # o Claude Code só lê esta pasta

SKILLS = ["conferir-escola", "registrar-sessao", "avaliacao-pre-registrada", "revisao-espacada",
          "novo-curso", "sugestoes", "atualizar-motor", "voltar-versao"]

ARQUIVOS_MOTOR = [
    "capacidades.md", "comandos.md", "metodo.md", "modelos.md",
    "niveis.md", "persona.md", "seguranca.md", "versionamento.md",
]

# ------------------------------------------------- 1. versão num lugar só

RE_COPIA_VERSAO = re.compile(r"Motor v\d+\.\d+\.\d+|Roteador v\d+\.\d+|Motor conferido")


def checar_versao_copiada(r: Resultado) -> None:
    """Número de versão do motor ou do roteador fora da fonte (versionamento.md, seção 4)."""
    r.feitas.append("versao-copiada")
    for p in arquivos_versionados():
        c = rel(p)
        if p.suffix not in (".md", ".txt"):
            continue
        # Fontes e histórico: o cabeçalho de cada arquivo do motor, o roteador,
        # os changelogs, as cópias do template e as avaliações.
        if (
            c.startswith(("motor/", "projeto/motor/", "historico/", "avaliacoes/"))
            or c in ("CHANGELOG.md", "VERSOES.md", "criar-curso.md",
                     "escola/instrucoes.md", "projeto/escola/instrucoes.md",
                     "cartucho/escola/instrucoes.md", "cartucho/historico/mudancas.md")
        ):
            continue
        if c.startswith("cartucho/") and not eh_template():
            continue  # na escola, cartucho/ é cópia do template: o template confere
        linhas = ler(p).splitlines()
        fim_cabecalho = next((i for i, l in enumerate(linhas) if l.startswith("## ")), len(linhas))
        for n, linha in enumerate(linhas, 1):
            if eh_template() and n <= fim_cabecalho and linha.startswith("> **Status:"):
                continue  # no template, o cabeçalho de cada documento traz a versão em que ele mudou
            m = RE_COPIA_VERSAO.search(linha)
            if m:
                r.falha("versao-copiada", c, f"linha {n}: \"{m.group(0)}\" fora da fonte única (versionamento.md, seção 4)")


# ------------------------------------------- 2. estado e Markdown gerado (v0.3.0)


def checar_estado(r: Resultado) -> None:
    """O estado de cada curso valida contra os schemas, e o Markdown gerado bate com ele."""
    if eh_template():
        return
    r.feitas.append("estado")
    r.feitas.append("gerado")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import estado as E

    cursos = sorted(p.name for p in (RAIZ / "projeto" / "cursos").glob("*/") if (p / "registro").is_dir())
    for slug in cursos:
        if not (E.dir_estado(slug, RAIZ) / "curso.json").exists():
            r.falha("estado", f"estado/{slug}", "curso sem estado em JSON (motor v0.3.0): rode ferramentas/escola.py migrar")
            continue
        try:
            est = E.carregar(slug, RAIZ)
        except (ValueError, KeyError, E.ErroEstado) as e:
            r.falha("estado", f"estado/{slug}", f"estado ilegível: {e}")
            continue
        erros = E.validar(slug, est)
        for e in erros:
            r.falha("estado", f"estado/{slug}", e)
        if erros:
            continue
        for caminho, conteudo in E.arquivos_gerados(slug, est, RAIZ).items():
            atual = caminho.read_text(encoding="utf-8") if caminho.exists() else None
            if atual != conteudo:
                r.falha("gerado", rel(caminho), "difere do estado: foi editado à mão ou o escola.py gerar não rodou")
        hoje = date.today().isoformat()
        for a in est["avaliacoes"]["abertas"]:
            if a["data"] < hoje:
                r.aviso("avaliacao", f"estado/{slug}/avaliacoes.json",
                        f"{a['id']} segue aberta desde {a['data']}: sem revelação, vira \"sem pré-registro\" (metodo.md, seção 2)")
        for f in est["avaliacoes"]["fechadas"]:
            if not (RAIZ / f["pasta"] / "gabarito.md").exists():
                r.falha("avaliacao", f["pasta"], f"avaliação {f['id']} fechada sem os arquivos")


# ------------------------------------------------------ 3. estrutura mínima


def checar_estrutura(r: Resultado) -> None:
    r.feitas.append("estrutura")
    motor = dir_motor()
    for a in ARQUIVOS_MOTOR:
        if not (motor / a).exists():
            r.falha("estrutura", rel(motor / a), "arquivo do motor ausente")
    for s in SKILLS:
        if not (FONTE_SKILLS / s / "SKILL.md").exists():
            r.falha("estrutura", f".agents/skills/{s}/SKILL.md", "skill do Mestre ausente (motor/comandos.md)")
    if eh_template():
        for a in ("CHANGELOG.md", "VERSOES.md", "criar-curso.md", "cartucho/escola/instrucoes.md"):
            if not (RAIZ / a).exists():
                r.falha("estrutura", a, "arquivo do template ausente")
        return
    base = RAIZ / "projeto"
    for a in ("escola/instrucoes.md", "escola/discipulo.md", "escola/cursos.md"):
        if not (base / a).exists():
            r.falha("estrutura", f"projeto/{a}", "documento da escola ausente")
    for curso in sorted((base / "cursos").glob("*/")):
        for a in ("curso/instrucoes.md", "curso/grade.md", "curso/praticas.md", "registro/progresso.md"):
            if not (curso / a).exists():
                r.falha("estrutura", rel(curso / a), "documento do curso ausente")
    fonte = ler(base / "escola" / "instrucoes.md")
    if not re.search(r"Motor v\d+\.\d+\.\d+", fonte.split("\n## ", 1)[0]):
        r.falha("estrutura", "projeto/escola/instrucoes.md", "o cabeçalho não declara \"Motor vX.Y.Z\" (a fonte única)")


# ------------------------------------------------------- 4. sincronização


def checar_sincronia(r: Resultado) -> None:
    base_arq = RAIZ / "historico" / "sincronia.md"
    if eh_template() or not base_arq.exists():
        return
    r.feitas.append("sincronia")
    texto = ler(base_arq)
    estado = re.search(r"^estado:\s*(\S+)", texto, re.M)
    linhas = re.findall(r"^\| ([0-9a-f]{64}) \| (.+?) \|$", texto, re.M)
    if not estado or not linhas:
        r.falha("sincronia", rel(base_arq), "base sem estado ou sem tabela de hashes")
        return
    if estado.group(1) != "sincronizada":
        r.aviso("sincronia", rel(base_arq), f"estado {estado.group(1)}: a próxima conversa no projeto sincroniza")
        return
    listados = set()
    for h, doc in linhas:
        doc = doc.strip()
        caminho = RAIZ / "projeto" / ("instrucoes-coladas.md" if doc.startswith("(") else doc)
        listados.add(rel(caminho))
        if not caminho.exists():
            r.falha("sincronia", rel(caminho), "listado na base, mas ausente na foto")
        elif sha256(caminho) != h:
            r.falha("sincronia", rel(caminho), "hash diferente da base \"sincronizada\": documento mudou sem atualizar a base")
    for p in sorted((RAIZ / "projeto").rglob("*")):
        if p.is_file() and rel(p) not in listados:
            r.falha("sincronia", rel(p), "documento na foto que a base não conhece")


# ------------------------------------------------------------- 5. segredos

RE_SEGREDOS = [
    ("token do GitHub", re.compile(r"ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{40,}")),
    ("chave da Anthropic", re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}")),
    ("chave da AWS", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("token do Slack", re.compile(r"xox[abprs]-[A-Za-z0-9\-]{10,}")),
    ("chave privada", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("ANTHROPIC_API_KEY com valor", re.compile(r"ANTHROPIC_API_KEY\s*=\s*['\"]?[A-Za-z0-9_\-]{8,}")),
    ("chave da OpenAI", re.compile(r"sk-(?:proj|svcacct|admin)-[A-Za-z0-9_\-]{20,}")),
    ("chave do Google", re.compile(r"AIza[0-9A-Za-z_\-]{35}")),
    ("chave de API com valor", re.compile(r"(?:OPENAI|GEMINI|GOOGLE)_API_KEY\s*=\s*['\"]?[A-Za-z0-9_\-]{8,}")),
]


def checar_segredos(r: Resultado) -> None:
    r.feitas.append("segredo")
    for p in arquivos_versionados():
        texto = ler(p)
        for nome, rx in RE_SEGREDOS:
            if rx.search(texto):
                r.falha("segredo", rel(p), f"parece conter {nome} (motor/seguranca.md): remova e troque a credencial")


# ---------------------------------------------- 7. referências a seções

# Formas aceitas: "<arquivo>.md, seção N.N", "[<arquivo>.md](...), seções N e N", "`<arquivo>.md` (seção N)",
# "<arquivo> (seções N a N)" e, sem arquivo, a seção do próprio documento.
RE_SECAO = re.compile(r"seç(?:ão|ões)\s+(\d+(?:\.\d+)*)((?:\s*(?:,|e|a|ou)\s+\d+(?:\.\d+)*)*)")
RE_NUMERO = re.compile(r"\d+(?:\.\d+)*")
RE_ARQUIVO_ANTES = re.compile(r"([\w./-]+\.md)[`\])]*,?\s*\(?\s*$")
RE_NOME_ANTES = re.compile(r"(?<![\w./-])([a-z][\w-]*)\s+\($")  # "metodo (seção 5)"
RE_TITULO_NUMERADO = re.compile(r"^#{1,6}\s+(\d+(?:\.\d+)*)[.)\s]", re.M)
SEM_REFERENCIA = ("CHANGELOG.md", "VERSOES.md", "historico/*", "avaliacoes/*", "estado/*",
                  "projeto/cursos/*/registro/*", "cursos/*/registro/*", "ferramentas/testes/*")


def titulos_numerados(p: Path, cache: dict[Path, set[str]]) -> set[str]:
    if p not in cache:
        cache[p] = set(RE_TITULO_NUMERADO.findall(ler(p)))
    return cache[p]


def resolver_md(nome: str, origem: Path, por_nome: dict[str, list[Path]]) -> Path | None:
    for c in (origem.parent / nome, RAIZ / nome, RAIZ / "projeto" / nome):
        c = c.resolve()
        if c.is_file() and RAIZ in c.parents:
            return c
    achados = por_nome.get(Path(nome).name, [])
    return achados[0] if len(achados) == 1 else None


def checar_referencias(r: Resultado) -> None:
    """Toda citação de seção aponta para um título que existe (a renumeração não deixa citação órfã)."""
    r.feitas.append("referencia")
    arquivos = [p for p in arquivos_versionados() if p.suffix in (".md", ".py", ".txt") and p.is_file()]
    por_nome: dict[str, list[Path]] = {}
    for p in arquivos:
        if p.suffix == ".md":
            por_nome.setdefault(p.name, []).append(p.resolve())
    cache: dict[Path, set[str]] = {}
    for p in arquivos:
        c = rel(p)
        if any(fnmatch.fnmatch(c, g) for g in SEM_REFERENCIA):
            continue
        for n, linha in enumerate(ler(p).splitlines(), 1):
            for m in RE_SECAO.finditer(linha):
                antes = RE_ARQUIVO_ANTES.search(linha[: m.start()])
                nome = RE_NOME_ANTES.search(linha[: m.start()])
                if antes:
                    alvo = resolver_md(antes.group(1), p, por_nome)
                elif nome and len(por_nome.get(nome.group(1) + ".md", [])) == 1:
                    alvo = por_nome[nome.group(1) + ".md"][0]
                else:
                    alvo = p.resolve()
                if alvo is None:
                    continue  # arquivo citado com marcador ou fora do repositório: nada a conferir
                titulos = titulos_numerados(alvo, cache)
                if not titulos:
                    continue  # o alvo não numera seções
                for num in RE_NUMERO.findall(m.group(0)):
                    if num not in titulos:
                        r.falha("referencia", f"{c}:{n}",
                                f"cita a seção {num} de {rel(alvo)}, que não existe (títulos numerados: "
                                f"{', '.join(sorted(titulos, key=versao_tupla))})")


# ------------------------------------------------------------ 6. avaliações


def checar_avaliacoes(r: Resultado) -> None:
    pasta = RAIZ / "avaliacoes"
    if not pasta.is_dir():
        return
    r.feitas.append("avaliacao")
    raso = (git("rev-parse", "--is-shallow-repository") or "").strip() == "true"
    for gab in sorted(pasta.rglob("gabarito.md")):
        d = gab.parent
        if not (d / "respostas.md").exists():
            r.falha("avaliacao", rel(d), "gabarito sem respostas.md (a revelação grava os dois juntos)")
        corr = d / "correcao.md"
        if not corr.exists():
            r.falha("avaliacao", rel(d), "gabarito sem correcao.md")
        else:
            m = re.search(r"SHA-256 do gabarito:\s*([0-9a-f]{64})", ler(corr))
            if not m:
                r.falha("avaliacao", rel(corr), "sem a linha \"SHA-256 do gabarito\"")
            elif m.group(1) != sha256(gab):
                r.falha("avaliacao", rel(gab), "o gabarito não bate com o hash mostrado antes da primeira pergunta")
        if raso:
            continue
        for a in (gab, d / "respostas.md"):
            if a.exists():
                commits = (git("log", "--format=%H", "--", rel(a)) or "").split()
                if len(commits) > 1:
                    r.falha("avaliacao", rel(a), f"mudou em {len(commits)} commits; gabarito e respostas não se reescrevem")
    if raso:
        r.aviso("avaliacao", "avaliacoes/", "clone raso: a checagem de reescrita só roda com o histórico inteiro (no CI)")


# ------------------------------------------- 7. regras de mudança (template)

RE_LINHA_CL = re.compile(r"^\| (v\d+\.\d+\.\d+) \| [^|]+ \| (.*) \|$", re.M)


def versao_tupla(v: str) -> tuple[int, ...]:
    return tuple(int(x) for x in v.lstrip("v").split("."))


def checar_template(r: Resultado, base: str | None) -> None:
    if not eh_template():
        return
    r.feitas.append("changelog")
    cl = RE_LINHA_CL.findall(ler(RAIZ / "CHANGELOG.md"))
    if not cl:
        r.falha("changelog", "CHANGELOG.md", "tabela de versões não encontrada")
        return
    versoes = [v for v, _ in cl]
    for a, b in zip(versoes, versoes[1:]):
        if versao_tupla(a) <= versao_tupla(b):
            r.falha("changelog", "CHANGELOG.md", f"{a} vem antes de {b}: a primeira linha precisa ser a mais nova")
    topo, texto_topo = cl[0]
    if "Compatibilidade:" not in texto_topo:
        r.falha("changelog", "CHANGELOG.md", f"{topo} não declara a compatibilidade")
    if len(cl) > 1 and re.search(r"Compatibilidade: (com migração|quebra)", texto_topo):
        nova, ant = versao_tupla(topo), versao_tupla(cl[1][0])
        if nova[:2] == ant[:2]:
            r.falha("semver", "CHANGELOG.md",
                    f"{topo} tem migração, mas só sobe o último número: migração ou funcionalidade sobe o do meio (versionamento.md, seção 4)")
    if not base or set(base) <= {"0"}:
        r.aviso("changelog", "-", "sem --base: regras de mudança (cabeçalho e compatibilidade) não conferidas")
        return
    mudados = (git("diff", "--name-only", f"{base}...HEAD") or git("diff", "--name-only", base, "HEAD") or "").split()
    if not mudados:
        return
    r.feitas.append("cabecalho")
    for c in mudados:
        if not c.endswith(".md") or c in ("CHANGELOG.md", "VERSOES.md") or not (RAIZ / c).exists():
            continue
        cab = ler(RAIZ / c).split("\n## ", 1)[0]
        m = re.search(r"Motor (v\d+\.\d+\.\d+)", cab)
        obrigatorio = c.startswith("motor/") or c == "criar-curso.md"
        if obrigatorio or m:  # documento que declara a versão no cabeçalho precisa da versão nova
            if not m or m.group(1) != topo:
                r.falha("cabecalho", c, f"mudou nesta versão, mas o cabeçalho diz {m.group(1) if m else 'nada'}; deve dizer {topo}")
    toca_registro = any(c.startswith(("cartucho/registro/", "cartucho/curso/")) or c == "motor/modelos.md" for c in mudados)
    if toca_registro and re.search(r"Compatibilidade: total\*\*(?! \(sem campo novo)", texto_topo):
        r.falha(
            "compatibilidade", "CHANGELOG.md",
            f"{topo} mexe em modelo de registro e se declara \"total\": campo novo é \"com migração\" "
            "(versionamento.md, seção 8.1). Se não há campo novo, escreva \"**Compatibilidade: total** (sem campo novo em registro: <motivo>)\"",
        )


# ------------------------------------- 8. skills e regras do repositório (v0.5.0)

RE_NOME_SKILL = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def frontmatter(texto: str) -> dict[str, str] | None:
    """Lê o frontmatter YAML simples de um SKILL.md (chave: valor numa linha)."""
    linhas = texto.split("\n")
    if not linhas or linhas[0].strip() != "---":
        return None
    campos: dict[str, str] = {}
    for linha in linhas[1:]:
        if linha.strip() == "---":
            return campos
        m = re.match(r"^([a-z][a-z-]*):\s*(.*)$", linha)
        if m:
            campos[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return None


def arquivos_de(pasta: Path) -> dict[str, bytes]:
    if not pasta.is_dir():
        return {}
    return {p.relative_to(pasta).as_posix(): p.read_bytes() for p in sorted(pasta.rglob("*"))
            if p.is_file() and "__pycache__" not in p.parts}


def checar_skills(r: Resultado) -> None:
    """Skills seguem a especificação Agent Skills, e .claude/skills é cópia fiel de .agents/skills."""
    r.feitas.append("skills")
    for pasta in (FONTE_SKILLS, COPIA_SKILLS):
        for sk in sorted(pasta.glob("*/SKILL.md")):
            c = rel(sk)
            fm = frontmatter(ler(sk))
            if fm is None:
                r.falha("skills", c, "sem frontmatter (--- name/description ---) da especificação Agent Skills")
                continue
            nome, desc = fm.get("name", ""), fm.get("description", "")
            if nome != sk.parent.name:
                r.falha("skills", c, f"name \"{nome}\" diferente da pasta \"{sk.parent.name}\" (agentskills.io/specification)")
            elif not RE_NOME_SKILL.match(nome) or len(nome) > 64:
                r.falha("skills", c, "name só com minúsculas, números e hífen simples, até 64 caracteres")
            if not 1 <= len(desc) <= 1024:
                r.falha("skills", c, f"description com {len(desc)} caracteres (de 1 a 1024)")
    fonte, copia = arquivos_de(FONTE_SKILLS), arquivos_de(COPIA_SKILLS)
    for nome, dados in fonte.items():
        if nome not in copia:
            r.falha("skills", f".claude/skills/{nome}", "falta na cópia: rode verificar.py --corrigir-skills")
        elif copia[nome] != dados:
            r.falha("skills", f".claude/skills/{nome}", "difere de .agents/skills (a fonte): rode verificar.py --corrigir-skills")
    for d in sorted({n.split("/", 1)[0] for n in copia} - {n.split("/", 1)[0] for n in fonte}):
        r.aviso("skills", f".claude/skills/{d}", "skill só no Claude: mova para .agents/skills para valer em qualquer agente")


def corrigir_skills() -> int:
    if not FONTE_SKILLS.is_dir():
        print("Não há .agents/skills/ neste repositório.")
        return 1
    n = 0
    for nome, dados in arquivos_de(FONTE_SKILLS).items():
        destino = COPIA_SKILLS / nome
        if not destino.exists() or destino.read_bytes() != dados:
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_bytes(dados)
            n += 1
    print(f"Cópia .claude/skills atualizada a partir de .agents/skills: {n} arquivo(s).")
    return 0


def checar_agentes(r: Resultado) -> None:
    """AGENTS.md é a regra do repositório para qualquer agente; o CLAUDE.md só importa."""
    r.feitas.append("agentes")
    agents, claude = RAIZ / "AGENTS.md", RAIZ / "CLAUDE.md"
    if not agents.exists():
        r.falha("agentes", "AGENTS.md", "regras do repositório ausentes: AGENTS.md é o arquivo que qualquer agente lê (cartucho/escola/AGENTS.md)")
    elif "{{" in re.sub(r"`[^`]*`", "", ler(agents)):
        r.falha("agentes", "AGENTS.md", "marcador {{...}} sobrando")
    if claude.exists() and "@AGENTS.md" not in [l.strip() for l in ler(claude).splitlines()]:
        r.falha("agentes", "CLAUDE.md", "sem a linha \"@AGENTS.md\": as regras ficam no AGENTS.md, e o CLAUDE.md só importa e acrescenta o que é do Claude")


# ------------------------------------------- 9. links relativos e âncoras (v0.5.0)

RE_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
# Documentos do template; os do projeto (projeto/) usam caminhos a partir da raiz do projeto.
COM_LINK = ("motor/*", "adaptadores/*", "cartucho/*", ".agents/skills/*", ".claude/skills/*",
            "criar-curso.md", "comece-aqui.md", "README.md", "AGENTS.md", "CLAUDE.md")


def ancoras(p: Path, cache: dict[Path, set[str]]) -> set[str]:
    """Âncoras no formato do GitHub: minúsculas, sem pontuação, espaço vira hífen."""
    if p not in cache:
        vistas: dict[str, int] = {}
        saida = set()
        for m in re.finditer(r"^#{1,6}\s+(.+?)\s*#*\s*$", ler(p), re.M):
            texto = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", m.group(1)).replace("`", "").lower()
            slug = re.sub(r"[^\w\- ]", "", texto).replace(" ", "-")
            n = vistas.get(slug, 0)
            vistas[slug] = n + 1
            saida.add(slug if n == 0 else f"{slug}-{n}")
        cache[p] = saida
    return cache[p]


def checar_links(r: Resultado) -> None:
    """Link relativo aponta para arquivo que existe e, com #, para um título que existe.

    Só no template: na escola, esses documentos são cópias, e o motor pode morar em projeto/motor/.
    """
    if not eh_template():
        return
    r.feitas.append("link")
    cache: dict[Path, set[str]] = {}
    for p in arquivos_versionados():
        c = rel(p)
        if p.suffix != ".md" or not any(fnmatch.fnmatch(c, g) for g in COM_LINK):
            continue
        for n, linha in enumerate(ler(p).splitlines(), 1):
            for m in RE_LINK.finditer(linha):
                alvo = m.group(1)
                if alvo.startswith(("http://", "https://", "mailto:", "<")) or "{{" in alvo:
                    continue
                caminho, _, ancora = alvo.partition("#")
                destino = (p.parent / caminho).resolve() if caminho else p.resolve()
                if not destino.exists():
                    r.falha("link", f"{c}:{n}", f"link para {caminho}, que não existe")
                elif ancora and destino.suffix == ".md" and ancora not in ancoras(destino, cache):
                    r.falha("link", f"{c}:{n}", f"âncora #{ancora} não existe em {rel(destino)}")


# ------------------------------------------------------------------ main


def instalar() -> int:
    if git("config", "core.hooksPath", ".githooks") is None:
        print("Não consegui configurar o git neste clone.")
        return 1
    print("Hook de pre-push ligado (.githooks/pre-push): o verificador roda antes de cada push.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", help="commit de base para as regras de mudança (PR ou push)")
    ap.add_argument("--instalar", action="store_true", help="liga o hook de pre-push neste clone")
    ap.add_argument("--corrigir-skills", action="store_true", help="refaz .claude/skills a partir de .agents/skills")
    args = ap.parse_args()
    if args.instalar:
        return instalar()
    if args.corrigir_skills:
        return corrigir_skills()

    r = Resultado()
    checar_estrutura(r)
    checar_versao_copiada(r)
    checar_estado(r)
    checar_sincronia(r)
    checar_segredos(r)
    checar_referencias(r)
    checar_avaliacoes(r)
    checar_skills(r)
    checar_agentes(r)
    checar_links(r)
    checar_template(r, args.base)

    tipo = "template" if eh_template() else "escola"
    print(f"Verificador ({tipo}): {', '.join(r.feitas)}")
    for chk, c, msg in r.avisos:
        print(f"  ! [{chk}] {c}: {msg}")
    for chk, c, msg in r.falhas:
        print(f"  ✗ [{chk}] {c}: {msg}")
    if r.falhas:
        print(f"{len(r.falhas)} falha(s). Corrija antes de gravar (versionamento.md, seção 8.7).")
        return 1
    print("Tudo certo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
