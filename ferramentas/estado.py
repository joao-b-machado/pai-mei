"""Estado da escola em JSON e o Markdown gerado dele (motor v0.3.0).

O estado de cada curso vive em estado/<slug>/ (só no repositório):
    curso.json      painel: onde estamos, módulos, visão geral, últimos REGISTROs
    nivel.json      trilhas e níveis
    revisoes.json   agenda de revisão espaçada
    avaliacoes.json avaliações abertas (hash registrado) e fechadas
    modulos/<código>.json  um arquivo por módulo começado

O painel, o nível e os arquivos de módulo em projeto/cursos/<slug>/registro/ são
gerados daqui e nunca se editam à mão. Só biblioteca padrão do Python.
"""

from __future__ import annotations

import json
import os
import re
import tempfile
from datetime import date, datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIR_SCHEMAS = Path(__file__).resolve().parent / "schemas"

ESTADOS_PASSO = ("✅", "▶️", "⬜")
SECOES_MODULO = [
    ("gate", "Gate"),
    ("leitura", "Leitura"),
    ("praticas", "Práticas"),
    ("onde_acertou", "Onde acertou"),
    ("onde_errou", "Onde errou / precisa reforçar"),
    ("a_ensinar", "A ensinar"),
    ("recuperacoes", "Recuperações pendentes"),
    ("revisoes", "Revisões espaçadas"),
]
TITULOS_PAINEL = [
    "## 1. Onde estamos",
    "## 2. Módulos",
    "## 3. Visão geral do discípulo",
    "## 4. Agenda de revisão espaçada",
    "## 5. Últimos REGISTROs (só os 3 mais recentes)",
]
ROTULOS_OBRIGATORIOS = ["Nível", "Módulo atual", "Template consultado em", "Palavra do Mestre", "Mapa do módulo", "Próxima ação"]
MAX_REGISTROS = 3


class ErroEstado(Exception):
    pass


# ------------------------------------------------------------------ arquivos


def dir_estado(slug: str, raiz: Path = RAIZ) -> Path:
    return raiz / "estado" / slug


def dir_registro(slug: str, raiz: Path = RAIZ) -> Path:
    return raiz / "projeto" / "cursos" / slug / "registro"


def ler_json(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def gravar_json(p: Path, dados: dict) -> None:
    """Gravação atômica: arquivo temporário na mesma pasta, fsync e troca de nome.

    Uma queda no meio deixa o arquivo antigo inteiro, nunca um JSON pela metade (v0.5.0).
    """
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=f".{p.name}.", suffix=".tmp", dir=p.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(dados, ensure_ascii=False, indent=2) + "\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, p)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def cursos_com_estado(raiz: Path = RAIZ) -> list[str]:
    base = raiz / "estado"
    return sorted(p.name for p in base.iterdir() if p.is_dir()) if base.is_dir() else []


def carregar(slug: str, raiz: Path = RAIZ) -> dict:
    d = dir_estado(slug, raiz)
    if not (d / "curso.json").exists():
        raise ErroEstado(f"estado/{slug}/curso.json não existe")
    est = {
        "curso": ler_json(d / "curso.json"),
        "nivel": ler_json(d / "nivel.json") if (d / "nivel.json").exists() else None,
        "revisoes": ler_json(d / "revisoes.json") if (d / "revisoes.json").exists() else {"schema": "revisoes/1", "itens": []},
        "avaliacoes": ler_json(d / "avaliacoes.json") if (d / "avaliacoes.json").exists() else {"schema": "avaliacoes/1", "abertas": [], "fechadas": []},
        "modulos": {},
    }
    for p in sorted((d / "modulos").glob("*.json")) if (d / "modulos").is_dir() else []:
        m = ler_json(p)
        est["modulos"][m["codigo"]] = m
    return est


def salvar(slug: str, est: dict, raiz: Path = RAIZ) -> None:
    d = dir_estado(slug, raiz)
    gravar_json(d / "curso.json", est["curso"])
    if est.get("nivel") is not None:
        gravar_json(d / "nivel.json", est["nivel"])
    gravar_json(d / "revisoes.json", est["revisoes"])
    gravar_json(d / "avaliacoes.json", est["avaliacoes"])
    for cod, m in est["modulos"].items():
        gravar_json(d / "modulos" / f"{cod}.json", m)


# ---------------------------------------------------------- validação (schema)


def _tipo_ok(valor, tipo: str) -> bool:
    return {
        "object": isinstance(valor, dict),
        "array": isinstance(valor, list),
        "string": isinstance(valor, str),
        "integer": isinstance(valor, int) and not isinstance(valor, bool),
        "boolean": isinstance(valor, bool),
        "null": valor is None,
    }[tipo]


def validar_schema(valor, schema: dict, caminho: str = "$") -> list[str]:
    """Subconjunto do JSON Schema: type, required, properties, additionalProperties,
    items, enum, const, pattern, minLength, minItems, maxItems."""
    erros: list[str] = []
    tipos = schema.get("type")
    if tipos:
        tipos = [tipos] if isinstance(tipos, str) else tipos
        if not any(_tipo_ok(valor, t) for t in tipos):
            return [f"{caminho}: esperava {'|'.join(tipos)}"]
    if "const" in schema and valor != schema["const"]:
        erros.append(f"{caminho}: deve ser {schema['const']!r}")
    if "enum" in schema and valor not in schema["enum"]:
        erros.append(f"{caminho}: valor {valor!r} fora de {schema['enum']}")
    if isinstance(valor, str):
        if "pattern" in schema and not re.search(schema["pattern"], valor):
            erros.append(f"{caminho}: {valor!r} não segue o formato {schema['pattern']}")
        if len(valor) < schema.get("minLength", 0):
            erros.append(f"{caminho}: vazio")
    if isinstance(valor, list):
        if len(valor) < schema.get("minItems", 0):
            erros.append(f"{caminho}: precisa de pelo menos {schema['minItems']} item(ns)")
        if "maxItems" in schema and len(valor) > schema["maxItems"]:
            erros.append(f"{caminho}: no máximo {schema['maxItems']} item(ns)")
        if "items" in schema:
            for i, item in enumerate(valor):
                erros += validar_schema(item, schema["items"], f"{caminho}[{i}]")
    if isinstance(valor, dict):
        for req in schema.get("required", []):
            if req not in valor:
                erros.append(f"{caminho}: falta \"{req}\"")
        props = schema.get("properties", {})
        for k, v in valor.items():
            if k in props:
                erros += validar_schema(v, props[k], f"{caminho}.{k}")
            elif schema.get("additionalProperties") is False:
                erros.append(f"{caminho}: campo \"{k}\" não existe no modelo")
    return erros


def schema(nome: str) -> dict:
    return ler_json(DIR_SCHEMAS / f"{nome}.schema.json")


def validar(slug: str, est: dict) -> list[str]:
    """Erros de schema e de regra do modelo (motor/modelos.md)."""
    erros = [f"curso.json {e}" for e in validar_schema(est["curso"], schema("curso"))]
    if est["nivel"] is not None:
        erros += [f"nivel.json {e}" for e in validar_schema(est["nivel"], schema("nivel"))]
    erros += [f"revisoes.json {e}" for e in validar_schema(est["revisoes"], schema("revisoes"))]
    erros += [f"avaliacoes.json {e}" for e in validar_schema(est["avaliacoes"], schema("avaliacoes"))]
    for cod, m in est["modulos"].items():
        erros += [f"modulos/{cod}.json {e}" for e in validar_schema(m, schema("modulo"))]
    if erros:
        return erros
    curso = est["curso"]
    rotulos = [i["rotulo"] for i in curso["onde_estamos"]]
    for r in ROTULOS_OBRIGATORIOS:
        if r not in rotulos:
            erros.append(f"curso.json: falta a linha \"{r}\" em onde_estamos (motor/modelos.md)")
    atual = curso.get("modulo_atual")
    if atual and atual not in est["modulos"]:
        erros.append(f"curso.json: modulo_atual {atual} sem estado/{slug}/modulos/{atual}.json")
    if any(i.get("derivado") == "nivel" for i in curso["onde_estamos"]) and est["nivel"] is None:
        erros.append("curso.json: a linha Nível é derivada, mas não há nivel.json")
    return erros


# ------------------------------------------------------------- datas


def data_br(iso: str) -> str:
    return datetime.strptime(iso, "%Y-%m-%d").strftime("%d/%m/%Y")


def hoje_iso() -> str:
    return date.today().isoformat()


# ----------------------------------------------------------- derivações


def linha_nivel(nivel: dict) -> str:
    trilhas = [s for s in nivel["secoes"] if s["tipo"] == "trilha"]
    nomes = {t["nome_nivel"] for t in trilhas}
    if len(nomes) == 1:
        corpo = " · ".join(f"{t['nome_curto']} {t['nivel']}" for t in trilhas) + f" ({nomes.pop()})"
    else:
        corpo = " · ".join(f"{t['nome_curto']} {t['nivel']} ({t['nome_nivel']})" for t in trilhas)
    return f"{corpo} → [nivel.md](nivel.md)"


def linha_mapa(mod: dict | None) -> str:
    if not mod or not mod["roteiro"]["passos"]:
        return "⬜ ainda não começou"
    itens = " · ".join(f"{p['estado']} {i} {p['rotulo']}" for i, p in enumerate(mod["roteiro"]["passos"], 1))
    return f"{itens} → [{mod['codigo']}](modulos/{mod['arquivo']}.md)"


def revisoes_do_modulo(revisoes: dict, codigo: str) -> list[dict]:
    return sorted((r for r in revisoes["itens"] if r["modulo"] == codigo), key=lambda r: r["data"])


# ------------------------------------------------------------- geração


def _secao(titulo: str, linhas: list[str]) -> str:
    return titulo + "\n" + "\n".join(linhas if linhas else ["—"])


def gerar_modulo(mod: dict, revisoes: dict) -> str:
    partes = [f"# {mod['titulo']}", f"*{mod['epigrafe']}*",
              "\n".join([f"> **Status: REGISTRO.** {mod['status']}"] + mod.get("cabecalho_extra", []))]
    r = mod["roteiro"]
    rot = [f"{i}. {p['estado']} {p['texto']}" for i, p in enumerate(r["passos"], 1)] or ["—"]
    bloco = "## Roteiro\n" + "\n".join(rot) + f"\n\nParou em: {r['parou_em']}"
    if r.get("extra"):
        bloco += "\n\n" + "\n".join(r["extra"])
    partes.append(bloco)
    secoes = mod["secoes"]
    for chave, titulo in SECOES_MODULO[:2]:
        partes.append(_secao(f"## {titulo}", secoes[chave]))
    sess = "## Sessões"
    if mod["sessoes"]:
        sess += "\n" + "\n\n".join(f"### {s['titulo']}\n" + "\n".join(s["linhas"]) for s in mod["sessoes"])
    else:
        sess += "\n—"
    partes.append(sess)
    for chave, titulo in SECOES_MODULO[2:]:
        linhas = secoes[chave]
        if chave == "revisoes":
            revs = revisoes_do_modulo(revisoes, mod["codigo"])
            if revs:
                linhas = [f"- {v['tipo']} ({data_br(v['data'])}): "
                          + (f"feita — {v['resultado']}" if v["status"] == "feita" else "pendente") for v in revs]
        partes.append(_secao(f"## {titulo}", linhas))
    return "\n\n".join(partes) + "\n"


def gerar_nivel(nivel: dict) -> str:
    partes = [f"# {nivel['titulo']}", "\n".join(nivel["cabecalho"])]
    for s in nivel["secoes"]:
        if s["tipo"] == "trilha":
            cab = f"## {s['nome']} — Nível {s['nivel']}, {s['nome_nivel']} (desde {s['desde']})"
        else:
            cab = f"## {s['titulo']}"
        partes.append(cab + ("\n" + "\n".join(s["corpo"]) if s["corpo"] else ""))
    return "\n\n".join(partes) + "\n"


def gerar_painel(est: dict) -> str:
    curso, nivel = est["curso"], est["nivel"]
    mod = est["modulos"].get(curso.get("modulo_atual") or "")
    itens = []
    for i in curso["onde_estamos"]:
        der = i.get("derivado")
        valor = (linha_nivel(nivel) if der == "nivel" else linha_mapa(mod) if der == "mapa"
                 else mod["titulo"] if der == "modulo" and mod else i.get("valor", ""))
        itens.append(f"- **{i['rotulo']}:** {valor}")
    visao = []
    for e in curso["visao_geral"]:
        if "itens" in e:
            visao.append(f"**{e['rotulo']}:**")
            visao += [f"- {x}" for x in e["itens"]]
        else:
            visao.append(f"**{e['rotulo']}:** {e['valor']}")
    pendentes = sorted((r for r in est["revisoes"]["itens"] if r["status"] == "pendente"), key=lambda r: r["data"])
    agenda = ["| Data | O quê |", "|---|---|"] + (
        [f"| {data_br(r['data'])} | {r['o_que']} |" for r in pendentes] or ["| — | Nenhuma ainda |"])
    regs = ("\n\n".join(f"### {r['titulo']}\n" + "\n".join(r["linhas"]) for r in curso["registros"])
            if curso["registros"] else "Nenhum ainda.")
    partes = [f"# {curso['titulo']}", "\n".join(curso["cabecalho"]),
              f"**Última atualização:** {curso['atualizado_em']}",
              TITULOS_PAINEL[0] + "\n" + "\n".join(itens),
              TITULOS_PAINEL[1] + "\n" + "\n".join(curso["modulos_secao"]),
              TITULOS_PAINEL[2] + "\n" + "\n".join(visao),
              TITULOS_PAINEL[3] + "\n" + "\n".join(agenda),
              TITULOS_PAINEL[4] + "\n" + regs]
    return "\n\n".join(partes) + "\n"


def arquivos_gerados(slug: str, est: dict, raiz: Path = RAIZ) -> dict[Path, str]:
    """Caminho → conteúdo de tudo o que o estado gera para o curso."""
    reg = dir_registro(slug, raiz)
    saida = {reg / "progresso.md": gerar_painel(est)}
    if est["nivel"] is not None:
        saida[reg / "nivel.md"] = gerar_nivel(est["nivel"])
    for m in est["modulos"].values():
        saida[reg / "modulos" / f"{m['arquivo']}.md"] = gerar_modulo(m, est["revisoes"])
    return saida


# ------------------------------------------------- leitura do Markdown (migração)


def _secoes_md(texto: str, nivel: str = "## ") -> tuple[list[str], list[tuple[str, list[str]]]]:
    """Separa o texto em (linhas antes do primeiro título, [(título, linhas)])."""
    antes: list[str] = []
    secoes: list[tuple[str, list[str]]] = []
    for linha in texto.rstrip("\n").split("\n"):
        if linha.startswith(nivel):
            secoes.append((linha[len(nivel):], []))
        elif secoes:
            secoes[-1][1].append(linha)
        else:
            antes.append(linha)
    return antes, secoes


def _apara(linhas: list[str]) -> list[str]:
    i, j = 0, len(linhas)
    while i < j and not linhas[i].strip():
        i += 1
    while j > i and not linhas[j - 1].strip():
        j -= 1
    return linhas[i:j]


def _corpo(linhas: list[str]) -> list[str]:
    c = _apara(linhas)
    return [] if c == ["—"] else c


RE_PASSO = re.compile(r"^(\d+)\. (✅|▶️|⬜) (.*)$")


def ler_modulo_md(texto: str, codigo: str, arquivo: str) -> dict:
    antes, secoes = _secoes_md(texto)
    antes = _apara(antes)
    if not antes or not antes[0].startswith("# "):
        raise ErroEstado(f"{arquivo}.md: sem título")
    titulo = antes[0][2:]
    resto = [l for l in antes[1:] if l.strip()]
    epigrafe = next((l.strip()[1:-1] for l in resto if re.match(r"^[_*][^_*].*[_*]$", l.strip())), None)
    quotes = [l for l in resto if l.startswith(">")]
    if not epigrafe or not quotes or not quotes[0].startswith("> **Status: REGISTRO.** "):
        raise ErroEstado(f"{arquivo}.md: cabeçalho fora do modelo (epígrafe e Status: REGISTRO)")
    mod = {"schema": "modulo/1", "codigo": codigo, "arquivo": arquivo, "titulo": titulo, "epigrafe": epigrafe,
           "status": quotes[0][len("> **Status: REGISTRO.** "):], "cabecalho_extra": quotes[1:],
           "roteiro": None, "secoes": {}, "sessoes": []}
    mapa_titulos = {t: k for k, t in SECOES_MODULO}
    for titulo_sec, linhas in secoes:
        if titulo_sec == "Roteiro":
            corpo = _apara(linhas)
            passos, k = [], 0
            while k < len(corpo) and RE_PASSO.match(corpo[k]):
                m = RE_PASSO.match(corpo[k])
                passos.append({"estado": m.group(2), "texto": m.group(3), "rotulo": m.group(3)})
                k += 1
            resto_r = _apara(corpo[k:])
            if not resto_r or not resto_r[0].startswith("Parou em: "):
                raise ErroEstado(f"{arquivo}.md: roteiro sem a linha \"Parou em:\"")
            mod["roteiro"] = {"passos": passos, "parou_em": resto_r[0][len("Parou em: "):],
                              "extra": _apara(resto_r[1:])}
        elif titulo_sec == "Sessões":
            _, sess = _secoes_md("\n".join(linhas), "### ")
            mod["sessoes"] = [{"titulo": t, "linhas": _apara(l)} for t, l in sess]
        elif titulo_sec in mapa_titulos:
            mod["secoes"][mapa_titulos[titulo_sec]] = _corpo(linhas)
        else:
            raise ErroEstado(f"{arquivo}.md: seção \"{titulo_sec}\" fora do modelo")
    falta = [t for k, t in SECOES_MODULO if k not in mod["secoes"]] + ([] if mod["roteiro"] else ["Roteiro"])
    if falta:
        raise ErroEstado(f"{arquivo}.md: faltam as seções {falta}")
    return mod


RE_TRILHA = re.compile(r"^(.+) — Nível (\d+), (.+) \(desde (.+)\)$")


def ler_nivel_md(texto: str) -> dict:
    antes, secoes = _secoes_md(texto)
    antes = _apara(antes)
    nivel = {"schema": "nivel/1", "titulo": antes[0][2:], "cabecalho": _apara(antes[1:]), "secoes": []}
    for t, linhas in secoes:
        m = RE_TRILHA.match(t)
        if m:
            nivel["secoes"].append({"tipo": "trilha", "nome": m.group(1), "nome_curto": m.group(1),
                                    "nivel": int(m.group(2)), "nome_nivel": m.group(3), "desde": m.group(4),
                                    "corpo": _apara(linhas)})
        else:
            nivel["secoes"].append({"tipo": "texto", "titulo": t, "corpo": _apara(linhas)})
    return nivel


def ler_painel_md(texto: str, slug: str) -> dict:
    antes, secoes = _secoes_md(texto)
    antes = _apara(antes)
    cab = [l for l in antes[1:] if l.startswith(">")]
    data = next((l.split("**Última atualização:**", 1)[1].strip() for l in antes if "**Última atualização:**" in l), "")
    dic = {"## " + t: l for t, l in secoes}
    if [("## " + t) for t, _ in secoes] != TITULOS_PAINEL:
        raise ErroEstado("progresso.md: seções fora do modelo do painel")
    curso = {"schema": "curso/1", "curso": slug, "titulo": antes[0][2:], "cabecalho": cab,
             "atualizado_em": data, "modulo_atual": None, "onde_estamos": [], "modulos_secao": [],
             "visao_geral": [], "registros": []}
    for l in _apara(dic[TITULOS_PAINEL[0]]):
        m = re.match(r"^- \*\*(.+?):\*\* (.*)$", l)
        if not m:
            raise ErroEstado(f"progresso.md: linha fora do modelo em Onde estamos: {l}")
        curso["onde_estamos"].append({"rotulo": m.group(1), "valor": m.group(2)})
    curso["modulos_secao"] = _apara(dic[TITULOS_PAINEL[1]])
    for l in _apara(dic[TITULOS_PAINEL[2]]):
        m = re.match(r"^\*\*(.+?):\*\*(.*)$", l)
        if m and m.group(2).strip():
            curso["visao_geral"].append({"rotulo": m.group(1), "valor": m.group(2).strip()})
        elif m:
            curso["visao_geral"].append({"rotulo": m.group(1), "itens": []})
        elif l.startswith("- ") and curso["visao_geral"] and "itens" in curso["visao_geral"][-1]:
            curso["visao_geral"][-1]["itens"].append(l[2:])
        else:
            raise ErroEstado(f"progresso.md: linha fora do modelo na Visão geral: {l}")
    regs = _apara(dic[TITULOS_PAINEL[4]])
    if regs != ["Nenhum ainda."]:
        _, blocos = _secoes_md("\n".join(regs), "### ")
        curso["registros"] = [{"titulo": t, "linhas": _apara(l)} for t, l in blocos]
    return curso


def ler_agenda_md(texto: str) -> list[dict]:
    _, secoes = _secoes_md(texto)
    dic = {"## " + t: l for t, l in secoes}
    itens = []
    for l in _apara(dic.get(TITULOS_PAINEL[3], []))[2:]:
        m = re.match(r"^\| (\d{2})/(\d{2})/(\d{4}) \| (.*) \|$", l)
        if m:
            itens.append({"id": f"migrada-{len(itens) + 1}", "modulo": "?", "tipo": "D+?",
                          "data": f"{m.group(3)}-{m.group(2)}-{m.group(1)}", "o_que": m.group(4),
                          "status": "pendente", "resultado": None})
    return itens
