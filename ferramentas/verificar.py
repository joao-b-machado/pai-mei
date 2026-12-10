#!/usr/bin/env python3
"""Verificador da escola do Mestre Pai Mei (motor/versionamento.md, seção 9.7).

Confere, por código, as regras que o Mestre antes conferia de memória.
Roda no CI (GitHub Actions), no hook de pre-push e no hook do Claude Code.
Só usa a biblioteca padrão do Python 3: nada para instalar.

Uso:
    python3 ferramentas/verificar.py               # confere o repositório
    python3 ferramentas/verificar.py --base <sha>  # também as regras de mudança (PR ou push)
    python3 ferramentas/verificar.py --instalar    # liga o hook de pre-push neste clone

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


ARQUIVOS_MOTOR = [
    "capacidades.md", "comandos.md", "metodo.md", "modelos.md",
    "niveis.md", "persona.md", "seguranca.md", "versionamento.md",
]

# ------------------------------------------------- 1. versão num lugar só

RE_COPIA_VERSAO = re.compile(r"Motor v\d+\.\d+\.\d+|Roteador v\d+\.\d+|Motor conferido")


def checar_versao_copiada(r: Resultado) -> None:
    """Número de versão do motor ou do roteador fora da fonte (seção 4)."""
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


# ------------------------------------------ 2. registros conformes ao modelo

RE_BLOCO = re.compile(r"<!--\s*verificar:(\w+)\s*\n(.*?)-->", re.S)


def blocos_do_modelo() -> dict[str, dict[str, list[str]]]:
    """Lê os blocos <!-- verificar:... --> de modelos.md: o modelo é a fonte das regras."""
    texto = ler(dir_motor() / "modelos.md")
    blocos: dict[str, dict[str, list[str]]] = {}
    for nome, corpo in RE_BLOCO.findall(texto):
        regras: dict[str, list[str]] = {}
        for linha in corpo.strip().splitlines():
            if ":" not in linha:
                continue
            chave, valor = linha.split(":", 1)
            regras[chave.strip()] = [v.strip() for v in valor.split("|") if v.strip()]
        blocos[nome] = regras
    return blocos


def conferir_contra(r: Resultado, p: Path, regras: dict[str, list[str]], nome: str) -> None:
    texto = ler(p)
    linhas = texto.splitlines()
    titulos = [l for l in linhas if l.startswith("#")]
    for sec in regras.get("secoes", []):
        if not any(t.startswith(sec) for t in titulos):
            r.falha("registro-modelo", rel(p), f"falta a seção \"{sec}\" do modelo ({nome}, motor/modelos.md)")
    for item in regras.get("contem", []):
        if item not in texto:
            r.falha("registro-modelo", rel(p), f"falta \"{item}\" do modelo ({nome}, motor/modelos.md)")
    if regras.get("epigrafe", ["nao"])[0] == "sim":
        cabeca = linhas[:6]
        if not any(re.match(r"^\s*[_*][^_*].*[_*]\s*$", l) for l in cabeca):
            r.falha("registro-modelo", rel(p), f"falta a epígrafe em itálico no cabeçalho ({nome}, motor/modelos.md)")
    maximo = regras.get("max-registros")
    if maximo:
        qtd = sum(1 for l in linhas if l.startswith("### REGISTRO"))
        if qtd > int(maximo[0]):
            r.falha("registro-modelo", rel(p), f"{qtd} REGISTROs no painel; o máximo é {maximo[0]}")


def checar_registros(r: Resultado) -> None:
    if eh_template():
        return
    r.feitas.append("registro-modelo")
    blocos = blocos_do_modelo()
    if not blocos:
        r.falha("registro-modelo", rel(dir_motor() / "modelos.md"), "sem blocos <!-- verificar: --> no modelo")
        return
    for curso in sorted((RAIZ / "projeto" / "cursos").glob("*/")):
        painel = curso / "registro" / "progresso.md"
        if painel.exists() and "painel" in blocos:
            conferir_contra(r, painel, blocos["painel"], "painel")
        if "modulo" in blocos:
            for mod in sorted((curso / "registro" / "modulos").glob("*.md")):
                conferir_contra(r, mod, blocos["modulo"], "arquivo de módulo")


# ------------------------------------------------------ 3. estrutura mínima


def checar_estrutura(r: Resultado) -> None:
    r.feitas.append("estrutura")
    motor = dir_motor()
    for a in ARQUIVOS_MOTOR:
        if not (motor / a).exists():
            r.falha("estrutura", rel(motor / a), "arquivo do motor ausente")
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
]


def checar_segredos(r: Resultado) -> None:
    r.feitas.append("segredo")
    for p in arquivos_versionados():
        texto = ler(p)
        for nome, rx in RE_SEGREDOS:
            if rx.search(texto):
                r.falha("segredo", rel(p), f"parece conter {nome} (motor/seguranca.md): remova e troque a credencial")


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
            "(versionamento.md, seção 9.1). Se não há campo novo, escreva \"**Compatibilidade: total** (sem campo novo em registro: <motivo>)\"",
        )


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
    args = ap.parse_args()
    if args.instalar:
        return instalar()

    r = Resultado()
    checar_estrutura(r)
    checar_versao_copiada(r)
    checar_registros(r)
    checar_sincronia(r)
    checar_segredos(r)
    checar_avaliacoes(r)
    checar_template(r, args.base)

    tipo = "template" if eh_template() else "escola"
    print(f"Verificador ({tipo}): {', '.join(r.feitas)}")
    for chk, c, msg in r.avisos:
        print(f"  ! [{chk}] {c}: {msg}")
    for chk, c, msg in r.falhas:
        print(f"  ✗ [{chk}] {c}: {msg}")
    if r.falhas:
        print(f"{len(r.falhas)} falha(s). Corrija antes de gravar (versionamento.md, seção 9.7).")
        return 1
    print("Tudo certo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
