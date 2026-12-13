#!/usr/bin/env python3
"""Comandos mecânicos da escola do Mestre Pai Mei (motor v0.3.0).

O Mestre decide; o script grava. Tudo o que é contabilidade (estado do curso,
painel, agenda de revisão, hash de avaliação, atualização do motor) passa por aqui.

    escola.py conferir                      conferência de início de sessão, numa tela
    escola.py registrar --entrada X.json    grava o REGISTRO de uma sessão (schema: registrar)
    escola.py gerar [--curso S] [--checar]  gera o painel, o nível e os módulos a partir do estado
    escola.py novo-curso --plano P.json     instala um curso novo (documentos, índice, histórico, estado)
    escola.py iniciar --curso S ...         só o estado de um curso novo
    escola.py migrar --curso S              converte os registros em Markdown (motor < v0.3.0) para o estado
    escola.py revisao agendar|vencidas|concluir ...
    escola.py avaliacao abrir|revelar ...
    escola.py atualizar --template DIR [--aplicar]

Opção global --escola DIR: opera em outra escola (por exemplo, rodando o script do
template sobre uma escola que ainda não tem as ferramentas). Só biblioteca padrão.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import re
import secrets
import shutil
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import estado as E  # noqa: E402

RAIZ = E.RAIZ


def falhar(msg: str) -> None:
    print(f"✗ {msg}", file=sys.stderr)
    sys.exit(1)


def sha256_texto(t: str) -> str:
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def escrever_gerados(slug: str, est: dict, raiz: Path) -> list[Path]:
    mudados = []
    for caminho, conteudo in E.arquivos_gerados(slug, est, raiz).items():
        if not caminho.exists() or caminho.read_text(encoding="utf-8") != conteudo:
            caminho.parent.mkdir(parents=True, exist_ok=True)
            caminho.write_text(conteudo, encoding="utf-8")
            mudados.append(caminho)
    return mudados


def salvar_e_gerar(slug: str, est: dict, raiz: Path) -> list[Path]:
    erros = E.validar(slug, est)
    if erros:
        falhar("estado inválido, nada foi gravado:\n  " + "\n  ".join(erros))
    E.salvar(slug, est, raiz)
    return escrever_gerados(slug, est, raiz)


def versao_escola(raiz: Path) -> str | None:
    for p in (raiz / "projeto" / "escola" / "instrucoes.md", raiz / "escola" / "instrucoes.md"):
        if p.exists():
            m = re.search(r"Motor (v\d+\.\d+\.\d+)", p.read_text(encoding="utf-8").split("\n## ", 1)[0])
            return m.group(1) if m else None
    return None


# ---------------------------------------------------------------- conferir


def cmd_conferir(args, raiz: Path) -> int:
    print(f"Motor da escola: {versao_escola(raiz) or 'não declarado'} (cabeçalho de escola/instrucoes.md)")
    ver = raiz / "ferramentas" / "verificar.py"
    if ver.exists():
        r = subprocess.run([sys.executable, str(ver)], cwd=raiz, capture_output=True, text=True)
        falhas = [l for l in r.stdout.splitlines() if l.strip().startswith("✗")]
        print("Verificador: " + ("tudo certo" if r.returncode == 0 else f"{len(falhas)} falha(s)"))
        for l in falhas[:10]:
            print("  " + l.strip())
    base = raiz / "historico" / "sincronia.md"
    if base.exists():
        m = re.search(r"^estado:\s*(.+)$", base.read_text(encoding="utf-8"), re.M)
        print(f"Espelho do projeto: {m.group(1) if m else '?'}")
    rascunhos = sorted((raiz / "rascunhos").glob("*.json")) if (raiz / "rascunhos").is_dir() else []
    for r_ in rascunhos:
        print(f"Rascunho pendente (sessão sem terminal): {r_.relative_to(raiz)}; aplique com registrar --entrada e apague no mesmo commit")
    hoje = args.hoje or E.hoje_iso()
    for slug in E.cursos_com_estado(raiz):
        est = E.carregar(slug, raiz)
        atual = est["curso"].get("modulo_atual")
        mod = est["modulos"].get(atual or "")
        print(f"\nCurso {slug}: módulo {atual or '—'}")
        if mod:
            print(f"  Mapa: {E.linha_mapa(mod)}")
            print(f"  Parou em: {mod['roteiro']['parou_em']}")
        venc = [r for r in est["revisoes"]["itens"] if r["status"] == "pendente" and r["data"] <= hoje]
        print("  Revisões vencidas: " + (", ".join(f"{r['id']} ({E.data_br(r['data'])})" for r in venc) or "nenhuma"))
        if est["avaliacoes"]["abertas"]:
            print("  Avaliações abertas: " + ", ".join(a["id"] for a in est["avaliacoes"]["abertas"]))
    return 0


# ------------------------------------------------------------------ gerar


def cmd_gerar(args, raiz: Path) -> int:
    cursos = [args.curso] if args.curso else E.cursos_com_estado(raiz)
    diferentes = []
    for slug in cursos:
        est = E.carregar(slug, raiz)
        erros = E.validar(slug, est)
        if erros:
            falhar(f"estado/{slug} inválido:\n  " + "\n  ".join(erros))
        for caminho, conteudo in E.arquivos_gerados(slug, est, raiz).items():
            atual = caminho.read_text(encoding="utf-8") if caminho.exists() else None
            if atual != conteudo:
                diferentes.append(caminho)
                if not args.checar:
                    caminho.parent.mkdir(parents=True, exist_ok=True)
                    caminho.write_text(conteudo, encoding="utf-8")
    verbo = "diferem do estado" if args.checar else "gerados"
    for c in diferentes:
        print(f"  {c.relative_to(raiz)} ({verbo})")
    print(f"{len(diferentes)} arquivo(s) {verbo}.")
    return 1 if (args.checar and diferentes) else 0


# --------------------------------------------------------------- registrar


def aplicar_registro(est: dict, ent: dict) -> None:
    cod = ent["modulo"]
    if "novo_modulo" in ent:
        if cod in est["modulos"]:
            falhar(f"o módulo {cod} já existe: use os campos de atualização, não novo_modulo")
        n = ent["novo_modulo"]
        est["modulos"][cod] = {
            "schema": "modulo/1", "codigo": cod, "arquivo": n["arquivo"], "titulo": n["titulo"],
            "epigrafe": n["epigrafe"], "status": n["status"], "cabecalho_extra": [
                f"> Gerado de estado/{est['curso']['curso']}/modulos/{cod}.json pelo ferramentas/escola.py: não edite à mão."],
            "roteiro": {"passos": [{"estado": "⬜", "texto": p["texto"], "rotulo": p["rotulo"]} for p in n["passos"]],
                        "parou_em": ent["parou_em"], "extra": []},
            "secoes": {k: [] for k, _ in E.SECOES_MODULO}, "sessoes": [],
        }
    if cod not in est["modulos"]:
        falhar(f"o módulo {cod} não existe: na primeira aula, mande novo_modulo")
    mod = est["modulos"][cod]
    for campo in ("status", "epigrafe"):
        if campo in ent:
            mod[campo] = ent[campo]
    for p in ent.get("passos", []):
        i = p["passo"] - 1
        if not 0 <= i < len(mod["roteiro"]["passos"]):
            falhar(f"passo {p['passo']} não existe no roteiro de {cod}")
        for k in ("estado", "texto", "rotulo"):
            if k in p:
                mod["roteiro"]["passos"][i][k] = p[k]
    mod["roteiro"]["parou_em"] = ent["parou_em"]
    mod["sessoes"].append(ent["sessao"])
    for k, linhas in ent.get("acrescentar", {}).items():
        mod["secoes"][k] = mod["secoes"][k] + linhas
    for k, linhas in ent.get("substituir", {}).items():
        mod["secoes"][k] = linhas

    curso = est["curso"]
    pain = ent["painel"]
    itens = {i["rotulo"]: i for i in curso["onde_estamos"]}
    antiga = itens.get("Palavra do Mestre", {}).get("valor")
    if pain["palavra_do_mestre"] == antiga:
        falhar("a Palavra do Mestre se troca a cada sessão (motor/modelos.md): mande uma frase nova")
    novos = {"Palavra do Mestre": pain["palavra_do_mestre"], "Próxima ação": pain["proxima_acao"]}
    if "template_consultado_em" in pain:
        novos["Template consultado em"] = pain["template_consultado_em"]
    novos.update(pain.get("linhas", {}))
    for rotulo, valor in novos.items():
        if rotulo in itens:
            if itens[rotulo].get("derivado"):
                falhar(f"a linha \"{rotulo}\" do painel é derivada do estado: não se escreve à mão")
            itens[rotulo]["valor"] = valor
        else:
            curso["onde_estamos"].insert(len(curso["onde_estamos"]) - 1, {"rotulo": rotulo, "valor": valor})
    if "modulo_atual" in pain:
        curso["modulo_atual"] = pain["modulo_atual"]
    elif not curso.get("modulo_atual"):
        curso["modulo_atual"] = cod
    vis = {e["rotulo"]: e for e in curso["visao_geral"]}
    for rotulo, valor in pain.get("visao_geral", {}).items():
        novo = {"rotulo": rotulo, "itens": valor} if isinstance(valor, list) else {"rotulo": rotulo, "valor": valor}
        if rotulo in vis:
            vis[rotulo].clear()
            vis[rotulo].update(novo)
        else:
            curso["visao_geral"].append(novo)
    if "modulos_secao" in pain:
        curso["modulos_secao"] = pain["modulos_secao"]
    curso["registros"] = (curso["registros"] + [ent["registro"]])[-E.MAX_REGISTROS:]
    curso["atualizado_em"] = E.data_br(ent["data"])
    for r in ent.get("revisoes", []):
        agendar(est, cod, r["o_que"], r["base"], r.get("tipos"))
    for n in ent.get("nivel", []):
        if est["nivel"] is None:
            falhar("este curso não tem nível")
        alvo = next((s for s in est["nivel"]["secoes"]
                     if n["secao"] in (s.get("nome"), s.get("nome_curto"), s.get("titulo"))), None)
        if not alvo:
            falhar(f"seção de nível \"{n['secao']}\" não existe")
        for k in ("nivel", "nome_nivel", "desde", "corpo"):
            if k in n:
                if k != "corpo" and alvo["tipo"] != "trilha":
                    falhar(f"\"{k}\" só vale para trilha")
                alvo[k] = n[k]


def cmd_registrar(args, raiz: Path) -> int:
    texto = sys.stdin.read() if args.entrada == "-" else Path(args.entrada).read_text(encoding="utf-8")
    ent = json.loads(texto)
    erros = E.validar_schema(ent, E.schema("registrar"))
    if erros:
        falhar("entrada fora do schema registrar:\n  " + "\n  ".join(erros))
    slug = ent["curso"]
    est = E.carregar(slug, raiz)
    aplicar_registro(est, ent)
    mudados = salvar_e_gerar(slug, est, raiz)
    print(f"Registro de {slug}/{ent['modulo']} em {E.data_br(ent['data'])} gravado.")
    for c in mudados:
        print(f"  gerado: {c.relative_to(raiz)}")
    if args.commit:
        caminhos = [str(raiz / "estado" / slug), str(E.dir_registro(slug, raiz))]
        subprocess.run(["git", "add", "--", *caminhos], cwd=raiz, check=True)
        subprocess.run(["git", "commit", "-q", "-m", f"Registro: {slug} {ent['modulo']} {E.data_br(ent['data'])}"],
                       cwd=raiz, check=True)
        print("Commit feito (o push roda o verificador pelo hook).")
    return 0


# --------------------------------------------------------------- iniciar


def iniciar_curso(raiz: Path, slug: str, titulo: str, trilhas: list[tuple[str, str]], modulos: list[str],
                  diagnostico: str | None, palavra: str, data_iso: str, modulo_atual: str | None = None) -> list[Path]:
    """Cria estado/<slug>/ e gera o painel e o nível de um curso novo."""
    if (E.dir_estado(slug, raiz) / "curso.json").exists():
        falhar(f"estado/{slug} já existe: curso novo nunca sobrescreve curso antigo (criar-curso.md)")
    hoje = E.data_br(data_iso)
    secoes = []
    for nome, curto in trilhas:
        secoes.append({"tipo": "trilha", "nome": nome, "nome_curto": curto or nome, "nivel": 0,
                       "nome_nivel": "Pequeno gafanhoto", "desde": hoje,
                       "corpo": ["**Por que está aqui:** nível de partida. Pré-teste e diagnóstico calibram e não contam como evidência de nível. No modo iniciante, o andaime do Mestre também não conta.",
                                 "", "### Próximo: Nível 1, Gafanhoto", "**Previsão:** a definir na grade.", "",
                                 "| Critério | Status | Evidência |", "|---|---|---|"]})
    nivel = None
    if secoes:
        nivel = {"schema": "nivel/1", "titulo": f"Nível do gafanhoto — {titulo}",
                 "cabecalho": [f"> **Status: REGISTRO.** Atualizado em {hoje}. Regras em motor/niveis.md; critérios em cursos/{slug}/curso/criterios-de-nivel.md.",
                               f"> Gerado de estado/{slug}/nivel.json pelo ferramentas/escola.py: não edite à mão."],
                 "secoes": secoes + [
                     {"tipo": "texto", "titulo": "Pontos fortes que não sobem nível", "corpo": ["—"]},
                     {"tipo": "texto", "titulo": "Em observação", "corpo": ["Nenhuma trilha."]},
                     {"tipo": "texto", "titulo": "Histórico de níveis e exames",
                      "corpo": ["| Data | Trilha | Evento | Evidência |", "|---|---|---|---|", f"| {hoje} | Todas | Curso criado, nível 0 | — |"]}]}
    onde = [{"rotulo": "Nível", "derivado": "nivel"} if nivel else {"rotulo": "Nível", "valor": "curso sem nível"},
            {"rotulo": "Módulo atual", "derivado": "modulo", "valor": modulo_atual or "—"}]
    if diagnostico:
        onde.append({"rotulo": "Diagnóstico", "valor": diagnostico})
    onde += [{"rotulo": "Template consultado em", "valor": hoje},
             {"rotulo": "Palavra do Mestre", "valor": palavra},
             {"rotulo": "Mapa do módulo", "derivado": "mapa"},
             {"rotulo": "Próxima ação", "valor": f"/curso {slug} e /aula"}]
    linhas_mod = ["| Módulo | Status | Prova | Práticas | Tentativas (datas) | Detalhe |", "|---|---|---|---|---|---|"]
    linhas_mod += [f"| {m} | Não iniciado | — | — | — | — |" for m in modulos]
    curso = {"schema": "curso/1", "curso": slug, "titulo": f"Progresso — {titulo}",
             "cabecalho": ["> **Status: REGISTRO.** Painel resumido, mantido pelo Mestre. Ler no início de toda sessão.",
                           f"> O detalhe nasce no arquivo do módulo (cursos/{slug}/registro/modulos/); este painel só resume e aponta.",
                           "> Versões: o motor e o roteador no cabeçalho de escola/instrucoes.md; as regras e a grade no cabeçalho de cada arquivo do curso. O painel não as repete.",
                           f"> Gerado de estado/{slug}/curso.json pelo ferramentas/escola.py: não edite à mão."],
             "atualizado_em": hoje, "modulo_atual": None, "onde_estamos": onde, "modulos_secao": linhas_mod,
             "visao_geral": [{"rotulo": "Forte em", "valor": "—"}, {"rotulo": "Lacunas abertas", "valor": "nenhuma."},
                             {"rotulo": "A ensinar", "valor": "—"}, {"rotulo": "Lacunas fechadas", "valor": "nenhuma."}],
             "registros": []}
    est = {"curso": curso, "nivel": nivel, "revisoes": {"schema": "revisoes/1", "itens": []},
           "avaliacoes": {"schema": "avaliacoes/1", "abertas": [], "fechadas": []}, "modulos": {}}
    return salvar_e_gerar(slug, est, raiz)


def cmd_iniciar(args, raiz: Path) -> int:
    trilhas = [(n.strip(), c.strip()) for n, _, c in (t.partition("|") for t in filter(None, (args.trilhas or "").split(";")))]
    modulos = [m.strip() for m in filter(None, (args.modulos or "").split(";"))]
    mudados = iniciar_curso(raiz, args.curso, args.titulo, trilhas, modulos, args.diagnostico, args.palavra,
                            args.data or E.hoje_iso(), args.modulo_atual)
    print(f"Estado de {args.curso} criado em estado/{args.curso}/.")
    for c in mudados:
        print(f"  gerado: {c.relative_to(raiz)}")
    return 0


# ------------------------------------------------------------- novo-curso

DOCS_CURSO = {"instrucoes": "instrucoes.md", "grade": "grade.md", "praticas": "praticas.md",
              "biblioteca": "biblioteca.md", "criterios_de_nivel": "criterios-de-nivel.md"}


def titulos_obrigatorios(modelo: str) -> list[str]:
    """Títulos ## do modelo do cartucho que todo documento real precisa ter (sem marcador e sem condição)."""
    return [l for l in modelo.splitlines() if l.startswith("## ") and "{{" not in l and "(" not in l]


def conferir_documento(nome: str, texto: str, modelo: str) -> list[str]:
    erros = []
    linhas = texto.splitlines()
    if not linhas or not linhas[0].startswith("# "):
        erros.append(f"{nome}: a primeira linha precisa ser o título (# ...)")
    if "{{" in texto:
        erros.append(f"{nome}: sobrou marcador {{{{...}}}} do modelo")
    if not re.search(r"^> \*\*Status: (NORMA|REGISTRO)", texto, re.M):
        erros.append(f"{nome}: falta a linha de status (> **Status: ...**)")
    for t in titulos_obrigatorios(modelo):
        if not any(l.startswith(t) for l in linhas):
            erros.append(f"{nome}: falta a seção \"{t}\" do modelo")
    return erros


def slug_em_uso(raiz: Path, slug: str) -> str | None:
    if (raiz / "projeto" / "cursos" / slug).exists():
        return f"projeto/cursos/{slug} já existe"
    if (E.dir_estado(slug, raiz)).exists():
        return f"estado/{slug} já existe"
    indice = raiz / "projeto" / "escola" / "cursos.md"
    if indice.exists() and re.search(rf"^\| {re.escape(slug)} \|", indice.read_text(encoding="utf-8"), re.M):
        return f"o slug {slug} já está em escola/cursos.md"
    ramos = subprocess.run(["git", "branch", "-a", "--list", f"*curso/{slug}"], cwd=raiz, capture_output=True, text=True)
    if ramos.returncode == 0 and ramos.stdout.strip():
        return f"existe o ramo curso/{slug}"
    return None


def cmd_novo_curso(args, raiz: Path) -> int:
    plano = json.loads(Path(args.plano).read_text(encoding="utf-8"))
    erros = E.validar_schema(plano, E.schema("novo-curso"))
    if erros:
        falhar("plano fora do schema novo-curso:\n  " + "\n  ".join(erros))
    slug, data = plano["curso"], plano.get("data") or E.hoje_iso()
    hoje = E.data_br(data)
    motivo = slug_em_uso(raiz, slug)
    if motivo:
        falhar(f"{motivo}: curso novo nunca sobrescreve curso antigo; proponha outro slug ou /curso {slug} (criar-curso.md)")
    cart = raiz / "cartucho"
    if not cart.is_dir():
        falhar("cartucho/ não existe nesta escola: é arquivo fundamental do /novo-curso (criar-curso.md)")
    primeira = not (raiz / "projeto" / "escola" / "cursos.md").exists()
    if primeira and "escola" not in plano:
        falhar("primeira vez nesta escola: o plano precisa do bloco \"escola\" (perfil, idioma)")
    tem_nivel = bool(plano.get("trilhas"))
    docs = plano["documentos"]
    erros = []
    for chave, arq in DOCS_CURSO.items():
        if chave == "criterios_de_nivel" and not tem_nivel:
            continue
        if chave not in docs:
            erros.append(f"falta o documento {arq}")
            continue
        erros += conferir_documento(arq, docs[chave], (cart / "curso" / arq).read_text(encoding="utf-8"))
    if primeira:
        erros += conferir_documento("discipulo.md", plano["escola"]["discipulo"],
                                    (cart / "escola" / "discipulo.md").read_text(encoding="utf-8"))
    if erros:
        falhar("documentos fora do modelo do cartucho, nada foi gravado:\n  " + "\n  ".join(erros))

    base = raiz / "projeto"
    gravados: list[Path] = []

    def gravar(p: Path, texto: str) -> None:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(texto if texto.endswith("\n") else texto + "\n", encoding="utf-8")
        gravados.append(p)

    for chave, arq in DOCS_CURSO.items():
        if chave in docs:
            gravar(base / "cursos" / slug / "curso" / arq, docs[chave])
    sug = (cart / "registro" / "sugestoes.md").read_text(encoding="utf-8")
    gravar(base / "cursos" / slug / "registro" / "sugestoes.md",
           sug.replace("{{nome do curso}}", plano["titulo"]).replace("{{data}}", hoje))
    versao = versao_escola(raiz) or (versao_template(raiz) if (raiz / "CHANGELOG.md").exists() else "v?")
    hist = (cart / "historico" / "mudancas.md").read_text(encoding="utf-8")
    gravar(raiz / "historico" / slug / "mudancas.md",
           hist.replace("{{data}}", hoje).replace("motor v{{versão}}", f"motor {versao}")
               .replace("{{commit}}", f"Versao: {slug}-grade-v1.0"))
    linha = f"| {slug} | {plano['titulo']} | em andamento | {plano['perfil']} | {plano['modulo_atual'].split(' ')[0]} | {hoje} |"
    if primeira:
        idx = (cart / "escola" / "cursos.md").read_text(encoding="utf-8")
        idx = re.sub(r"^\| \{\{slug\}\}.*$", linha, idx, flags=re.M)
        idx = re.sub(r"\{\{nenhum ainda;[^}]*\}\}", "nenhum ainda.", idx).replace("{{data}}", hoje)
        gravar(base / "escola" / "cursos.md", idx)
        esc = plano["escola"]
        rot = (cart / "escola" / "instrucoes.md").read_text(encoding="utf-8")
        regras = "\n".join(esc.get("regras_globais", []))
        rot = (rot.replace("{{data}}", hoje).replace("Motor v{{versão do motor}}", f"Motor {versao}")
                  .replace('{{"Proposta, aguardando colagem" ou "Colado e validado em <data>"}}', "Proposta, aguardando colagem")
                  .replace("{{idioma}}", esc["idioma"]))
        rot = rot.replace("{{regras globais próprias do discípulo, se houver}}\n", regras + ("\n" if regras else ""))
        if "{{" in rot:
            falhar("o roteador do cartucho tem marcador que o script não conhece")
        gravar(base / "escola" / "instrucoes.md", rot)
        gravar(base / "escola" / "discipulo.md", esc["discipulo"])
        partes = rot.split("\n")
        k = 1
        while k < len(partes) and (partes[k].startswith("> ") or not partes[k].strip()):
            k += 1
        colar = "\n".join([partes[0], ""] + partes[k:])  # sem as linhas de cabeçalho (versionamento.md, seção 5)
        saida = raiz / ".saida" / "instrucoes-do-projeto.txt"
        saida.parent.mkdir(exist_ok=True)
        saida.write_text(colar, encoding="utf-8")
        modelo_agentes = cart / "escola" / "AGENTS.md"
        if modelo_agentes.exists() and not (raiz / "AGENTS.md").exists():
            ag = modelo_agentes.read_text(encoding="utf-8").replace("{{idioma}}", esc["idioma"])
            proprias = "".join(f"- {x}\n" for x in esc.get("regras_globais", []))
            ag = ag.replace("{{regras próprias da escola ou de um curso}}\n", proprias)
            if "{{" in re.sub(r"`[^`]*`", "", ag):
                falhar("o AGENTS.md do cartucho tem marcador que o script não conhece")
            gravar(raiz / "AGENTS.md", ag)
        if (cart / "escola" / "CLAUDE.md").exists() and not (raiz / "CLAUDE.md").exists():
            gravar(raiz / "CLAUDE.md", (cart / "escola" / "CLAUDE.md").read_text(encoding="utf-8"))
    else:
        p = base / "escola" / "cursos.md"
        linhas = p.read_text(encoding="utf-8").split("\n")
        ult = max(i for i, l in enumerate(linhas) if l.startswith("| "))
        linhas.insert(ult + 1, linha)
        gravar(p, "\n".join(linhas))
    garantir_gitignore(raiz)
    trilhas = [(t["nome"], t.get("curto", t["nome"])) for t in plano.get("trilhas", [])]
    gravados += iniciar_curso(raiz, slug, plano["titulo"], trilhas, plano.get("modulos", []), plano.get("diagnostico"),
                              plano["palavra_do_mestre"], data, plano["modulo_atual"])
    print(f"Curso {slug} gravado ({'primeira vez: escola criada' if primeira else 'escola existente'}).")
    for g in gravados:
        print(f"  {g.relative_to(raiz)}")
    if primeira:
        print("Instruções para colar: .saida/instrucoes-do-projeto.txt (entregue no chat; o discípulo cola e o Mestre valida).")
    ver = raiz / "ferramentas" / "verificar.py"
    if ver.exists():
        r = subprocess.run([sys.executable, str(ver)], cwd=raiz, capture_output=True, text=True)
        print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "")
        return r.returncode
    return 0


# ---------------------------------------------------------------- migrar

RE_ITEM_MAPA = re.compile(r"^(✅|▶️|⬜) (\d+) (.+)$")


def migrar_curso(slug: str, raiz: Path, forcar: bool = False) -> list[str]:
    reg = E.dir_registro(slug, raiz)
    if (E.dir_estado(slug, raiz) / "curso.json").exists():
        falhar(f"estado/{slug} já existe: a migração roda uma vez só")
    painel_md = (reg / "progresso.md").read_text(encoding="utf-8")
    curso = E.ler_painel_md(painel_md, slug)
    nivel = E.ler_nivel_md((reg / "nivel.md").read_text(encoding="utf-8")) if (reg / "nivel.md").exists() else None
    modulos = {}
    for p in sorted((reg / "modulos").glob("*.md")) if (reg / "modulos").is_dir() else []:
        cod = p.stem.split("-", 1)[0]
        modulos[cod] = E.ler_modulo_md(p.read_text(encoding="utf-8"), cod, p.stem)
    itens = {i["rotulo"]: i for i in curso["onde_estamos"]}
    atual = next((c for c, m in modulos.items() if m["titulo"] == itens.get("Módulo atual", {}).get("valor")), None)
    curso["modulo_atual"] = atual
    if atual:
        itens["Módulo atual"]["derivado"] = "modulo"
        del itens["Módulo atual"]["valor"]
    if nivel and "Nível" in itens:
        valor = itens["Nível"]["valor"].removesuffix(" → [nivel.md](nivel.md)")
        trilhas = [s for s in nivel["secoes"] if s["tipo"] == "trilha"]
        partes = re.sub(r" \([^()]*\)$", "", valor).split(" · ")
        if len(partes) == len(trilhas):
            for t, parte in zip(trilhas, partes):
                t["nome_curto"] = re.sub(r" \d+( \(.*\))?$", "", parte)
            if E.linha_nivel(nivel) == itens["Nível"]["valor"]:
                itens["Nível"]["derivado"] = "nivel"
                del itens["Nível"]["valor"]
    if atual and "Mapa do módulo" in itens:
        valor = itens["Mapa do módulo"]["valor"]
        lista = valor.split(" → [", 1)[0].split(" · ")
        passos = modulos[atual]["roteiro"]["passos"]
        achados = [RE_ITEM_MAPA.match(x) for x in lista]
        if len(achados) == len(passos) and all(achados):
            for p, m in zip(passos, achados):
                p["rotulo"] = m.group(3)
            if E.linha_mapa(modulos[atual]) == valor:
                itens["Mapa do módulo"]["derivado"] = "mapa"
                del itens["Mapa do módulo"]["valor"]
    est = {"curso": curso, "nivel": nivel,
           "revisoes": {"schema": "revisoes/1", "itens": E.ler_agenda_md(painel_md)},
           "avaliacoes": {"schema": "avaliacoes/1", "abertas": [], "fechadas": []}, "modulos": modulos}
    erros = E.validar(slug, est)
    if erros:
        falhar(f"migração de {slug}: o estado lido não passa no schema:\n  " + "\n  ".join(erros))
    # prova: o Markdown gerado a partir do estado tem de ser idêntico ao que existe
    diffs = []
    for caminho, conteudo in E.arquivos_gerados(slug, est, raiz).items():
        original = caminho.read_text(encoding="utf-8")
        if original != conteudo:
            diffs.append("".join(difflib.unified_diff(original.splitlines(True), conteudo.splitlines(True),
                                                      str(caminho.relative_to(raiz)), "gerado")))
    if diffs and not forcar:
        falhar("migração recusada: o Markdown gerado não sai idêntico ao original\n" + "\n".join(diffs))
    # aviso de arquivo gerado, acrescentado depois da prova de identidade
    aviso = "pelo ferramentas/escola.py: não edite à mão."
    curso["cabecalho"].append(f"> Gerado de estado/{slug}/curso.json {aviso}")
    if nivel:
        nivel["cabecalho"].append(f"> Gerado de estado/{slug}/nivel.json {aviso}")
    for cod, m in modulos.items():
        m.setdefault("cabecalho_extra", []).append(f"> Gerado de estado/{slug}/modulos/{cod}.json {aviso}")
    salvar_e_gerar(slug, est, raiz)
    return diffs


def cmd_migrar(args, raiz: Path) -> int:
    diffs = migrar_curso(args.curso, raiz, args.forcar)
    print(f"Migração de {args.curso} feita: Markdown gerado idêntico ao original"
          + (" (com --forcar e diferenças)" if diffs else "") + "; aviso de arquivo gerado acrescentado nos cabeçalhos.")
    return 0


# --------------------------------------------------------------- revisão


def agendar(est: dict, modulo: str, o_que: str, base: str, tipos: list[str] | None = None) -> list[dict]:
    novos = []
    for tipo in tipos or ["D+1", "D+7", "D+30"]:
        dias = int(tipo[2:])
        data = (date.fromisoformat(base) + timedelta(days=dias)).isoformat()
        ident = f"{modulo}-{tipo}-{base}"
        if any(r["id"] == ident for r in est["revisoes"]["itens"]):
            falhar(f"revisão {ident} já agendada")
        item = {"id": ident, "modulo": modulo, "tipo": tipo, "data": data, "o_que": f"{o_que} — {tipo}",
                "status": "pendente", "resultado": None}
        est["revisoes"]["itens"].append(item)
        novos.append(item)
    return novos


def cmd_revisao(args, raiz: Path) -> int:
    est = E.carregar(args.curso, raiz)
    if args.acao == "agendar":
        novos = agendar(est, args.modulo, args.o_que, args.base, args.tipos.split(",") if args.tipos else None)
        salvar_e_gerar(args.curso, est, raiz)
        for n in novos:
            print(f"Agendada: {n['id']} em {E.data_br(n['data'])}")
    elif args.acao == "vencidas":
        hoje = args.hoje or E.hoje_iso()
        venc = sorted((r for r in est["revisoes"]["itens"] if r["status"] == "pendente" and r["data"] <= hoje),
                      key=lambda r: r["data"])
        for r in venc:
            print(f"{r['id']}: {r['o_que']} (desde {E.data_br(r['data'])})")
        print(f"{len(venc)} revisão(ões) vencida(s).")
    elif args.acao == "concluir":
        item = next((r for r in est["revisoes"]["itens"] if r["id"] == args.id), None)
        if not item:
            falhar(f"revisão {args.id} não existe")
        item["status"], item["resultado"] = "feita", args.resultado
        salvar_e_gerar(args.curso, est, raiz)
        print(f"Revisão {args.id} concluída: {args.resultado}")
    return 0


# ------------------------------------------------------------- avaliação

DIR_ABERTA = ".avaliacao-aberta"


IGNORADOS = {
    f"{DIR_ABERTA}/": "# Gabarito de avaliação aberta: só no espaço de trabalho até a revelação (motor/metodo.md, seção 2)",
    ".saida/": "# Arquivos entregues no chat (instrucoes-do-projeto.txt)",
    "__pycache__/": "# Cache do Python das ferramentas",
}


def garantir_gitignore(raiz: Path) -> None:
    gi = raiz / ".gitignore"
    atual = gi.read_text(encoding="utf-8") if gi.exists() else ""
    linhas = atual.splitlines()
    novo = atual
    for entrada, comentario in IGNORADOS.items():
        if entrada not in linhas:
            novo += ("" if novo.endswith("\n") or not novo else "\n") + f"{comentario}\n{entrada}\n"
    if novo != atual:
        gi.write_text(novo, encoding="utf-8")


def cmd_avaliacao(args, raiz: Path) -> int:
    slug = args.curso
    est = E.carregar(slug, raiz)
    av = est["avaliacoes"]
    if args.acao == "abrir":
        data = args.data or E.hoje_iso()
        ident = f"{args.modulo.lower()}-{data}-{args.tipo}"
        if any(a["id"] == ident for a in av["abertas"] + av["fechadas"]):
            falhar(f"avaliação {ident} já existe")
        texto = Path(args.gabarito).read_text(encoding="utf-8")
        if not re.search(r"^nonce: [0-9a-f]{32}$", texto, re.M):
            texto = texto.rstrip("\n") + f"\n\nnonce: {secrets.token_hex(16)}\n"
        garantir_gitignore(raiz)
        dest = raiz / DIR_ABERTA / ident / "gabarito.md"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(texto, encoding="utf-8")
        h = sha256_texto(texto)
        av["abertas"].append({"id": ident, "curso": slug, "modulo": args.modulo, "tipo": args.tipo, "data": data, "sha256": h})
        salvar_e_gerar(slug, est, raiz)
        print(f"Avaliação {ident} aberta.\nSHA-256 do gabarito: {h}")
        print("Mostre o hash no chat e grave o estado (commit e push) antes da primeira pergunta.")
    elif args.acao == "revelar":
        item = next((a for a in av["abertas"] if a["id"] == args.id), None)
        if not item:
            falhar(f"avaliação aberta {args.id} não existe")
        gab = raiz / DIR_ABERTA / args.id / "gabarito.md"
        if not gab.exists():
            falhar("o gabarito sumiu do espaço de trabalho (outra conversa?): marque a avaliação \"sem pré-registro\" (motor/metodo.md, seção 2)")
        texto = gab.read_text(encoding="utf-8")
        if sha256_texto(texto) != item["sha256"]:
            falhar("o gabarito não bate com o hash registrado antes da primeira pergunta")
        pasta = raiz / "avaliacoes" / slug / item["modulo"].lower() / f"{item['data']}-{item['tipo']}"
        if pasta.exists():
            falhar(f"{pasta.relative_to(raiz)} já existe: avaliações não se reescrevem")
        corr = Path(args.correcao).read_text(encoding="utf-8")
        if "SHA-256 do gabarito:" not in corr:
            corr = f"SHA-256 do gabarito: {item['sha256']}, mostrado no chat antes da primeira pergunta e conferido na revelação\n\n" + corr
        pasta.mkdir(parents=True)
        (pasta / "gabarito.md").write_text(texto, encoding="utf-8")
        shutil.copyfile(args.respostas, pasta / "respostas.md")
        (pasta / "correcao.md").write_text(corr, encoding="utf-8")
        av["abertas"].remove(item)
        av["fechadas"].append({**item, "pasta": str(pasta.relative_to(raiz))})
        salvar_e_gerar(slug, est, raiz)
        shutil.rmtree(gab.parent)
        print(f"Avaliação {args.id} revelada: hash conferido, arquivos em {pasta.relative_to(raiz)}.")
        print("Grave tudo num commit só (motor/metodo.md, seção 2).")
    return 0


# -------------------------------------------------------------- atualizar

COPIAS_FERRAMENTAS = ["ferramentas", ".githooks", ".github/workflows/verificar.yml", ".claude/settings.json",
                      ".agents/skills", ".claude/skills"]


def versao_template(tpl: Path) -> str:
    m = re.search(r"^\| (v\d+\.\d+\.\d+) \|", (tpl / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
    if not m:
        falhar("CHANGELOG.md do template sem versão")
    return m.group(1)


def plano_atualizacao(tpl: Path, raiz: Path) -> list[tuple[Path, Path]]:
    destino_motor = raiz / "projeto" / "motor" if (raiz / "projeto" / "motor").is_dir() else raiz / "motor"
    pares = [(p, destino_motor / p.name) for p in sorted((tpl / "motor").glob("*.md"))]
    for item in COPIAS_FERRAMENTAS:
        origem = tpl / item
        if origem.is_dir():
            pares += [(p, raiz / p.relative_to(tpl)) for p in sorted(origem.rglob("*"))
                      if p.is_file() and "__pycache__" not in p.parts]
        elif origem.is_file():
            pares.append((origem, raiz / item))
    for item in ("criar-curso.md", "cartucho"):
        if (raiz / item).exists():
            origem = tpl / item
            if origem.is_dir():
                pares += [(p, raiz / p.relative_to(tpl)) for p in sorted(origem.rglob("*")) if p.is_file()]
            else:
                pares.append((origem, raiz / item))
    return [(o, d) for o, d in pares if not d.exists() or d.read_bytes() != o.read_bytes()]


TITULO_CLAUDE = "# Regras para o Claude neste repositório"
TITULO_AGENTES = "# Regras para agentes de IA neste repositório"
VALE_PARA = "Estas regras valem para qualquer agente que leia este arquivo: Claude Code, Codex, Gemini CLI, Devin ou outro."
LINHA_TRABALHO = ("  - este repositório nunca se liga a conta, organização ou agente do trabalho: "
                  "qualquer agente que o enxergue passa a seguir estas regras.")


def agentes_de_claude(texto: str) -> str:
    """Converte o CLAUDE.md de uma escola (até a v0.4.1) no AGENTS.md da v0.5.0, sem perder regra própria."""
    t = texto.replace(TITULO_CLAUDE, TITULO_AGENTES, 1)
    t = re.sub(r"seguem as skills de `\.claude/skills/`", "seguem as skills de `.agents/skills/` (cópia em `.claude/skills/`, para o Claude Code)", t)
    t = t.replace("Numa conversa do projeto com este repositório ligado", "Numa conversa do projeto da IA com este repositório ligado")
    linhas = t.split("\n")
    if VALE_PARA not in t:
        # fim do primeiro parágrafo depois do título
        i = 1
        while i < len(linhas) and not linhas[i].strip():
            i += 1
        while i < len(linhas) and linhas[i].strip():
            i += 1
        if i > 1 and not linhas[i - 1].startswith(("-", "#")):
            linhas[i - 1] = linhas[i - 1].rstrip() + " " + VALE_PARA
        else:
            linhas.insert(i, VALE_PARA)
    if "nunca se liga a conta" not in t:
        k = next((j for j, l in enumerate(linhas) if l.startswith("- **Segurança**")), None)
        if k is not None:
            fim = k + 1
            while fim < len(linhas) and linhas[fim].startswith("  - "):
                fim += 1
            if fim > k + 1 and linhas[fim - 1].endswith("."):
                linhas[fim - 1] = linhas[fim - 1][:-1] + ";"
            linhas.insert(fim, LINHA_TRABALHO)
        else:
            linhas.append("- **Segurança:**\n" + LINHA_TRABALHO)
    return "\n".join(linhas)


def migrar_regras_repositorio(tpl: Path, raiz: Path, aplicar: bool) -> list[str]:
    """v0.5.0: AGENTS.md vira a regra do repositório; o CLAUDE.md só importa (padrão aberto AGENTS.md)."""
    agents, claude = raiz / "AGENTS.md", raiz / "CLAUDE.md"
    modelo = tpl / "cartucho" / "escola" / "CLAUDE.md"
    if not modelo.exists():
        return []
    texto_claude = claude.read_text(encoding="utf-8") if claude.exists() else ""
    tem_import = "@AGENTS.md" in [l.strip() for l in texto_claude.splitlines()]
    acoes = []
    if not agents.exists():
        if not texto_claude:
            return ["aviso: sem AGENTS.md nem CLAUDE.md; crie o AGENTS.md a partir de cartucho/escola/AGENTS.md"]
        acoes.append("novo: AGENTS.md (convertido do CLAUDE.md da escola: regras próprias preservadas)")
        if aplicar:
            agents.write_text(agentes_de_claude(texto_claude), encoding="utf-8")
        acoes.append("troca: CLAUDE.md (só o import @AGENTS.md e o que é do Claude)")
        if aplicar:
            claude.write_text(modelo.read_text(encoding="utf-8"), encoding="utf-8")
    elif claude.exists() and not tem_import:
        acoes.append("aviso: AGENTS.md e CLAUDE.md já existem e o CLAUDE.md não importa o AGENTS.md; junte à mão "
                     "e deixe no CLAUDE.md a linha @AGENTS.md")
    elif not claude.exists():
        acoes.append("novo: CLAUDE.md (só o import @AGENTS.md)")
        if aplicar:
            claude.write_text(modelo.read_text(encoding="utf-8"), encoding="utf-8")
    return acoes


def cmd_atualizar(args, raiz: Path) -> int:
    tpl = Path(args.template).resolve()
    nova, atual = versao_template(tpl), versao_escola(raiz)
    print(f"Escola em {atual}; template em {nova}.")
    pares = plano_atualizacao(tpl, raiz)
    obsoletos = [p for p in (raiz / "cartucho" / "registro" / "progresso.md", raiz / "cartucho" / "registro" / "nivel.md")
                 if p.exists() and not (tpl / p.relative_to(raiz)).exists()]
    for o, d in pares:
        print(f"  {'novo' if not d.exists() else 'troca'}: {d.relative_to(raiz)}")
    for p in obsoletos:
        print(f"  remove: {p.relative_to(raiz)} (o template não tem mais)")
    cursos_md = [p.parent.parent.name for p in sorted((raiz / "projeto" / "cursos").glob("*/registro/progresso.md"))]
    migrar = [s for s in cursos_md if not (E.dir_estado(s, raiz) / "curso.json").exists()]
    for s in migrar:
        print(f"  migra: cursos/{s} para estado/{s}/ (registros em JSON)")
    for a in migrar_regras_repositorio(tpl, raiz, aplicar=False):
        print(f"  {a}")
    if not args.aplicar:
        print("Simulação. Rode com --aplicar num ramo atualizacao/<versão> (motor/versionamento.md, seção 8.3).")
        return 0
    for o, d in pares:
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(o, d)
        if o.stat().st_mode & 0o111:
            d.chmod(d.stat().st_mode | 0o111)
    for p in obsoletos:
        p.unlink()
    garantir_gitignore(raiz)
    migrar_regras_repositorio(tpl, raiz, aplicar=True)
    instr = raiz / "projeto" / "escola" / "instrucoes.md"
    if instr.exists() and atual:
        t = instr.read_text(encoding="utf-8")
        instr.write_text(t.replace(f"Motor {atual}.", f"Motor {nova}.", 1), encoding="utf-8")
    for s in migrar:
        migrar_curso(s, raiz)
        print(f"  migrado: {s}")
    base = raiz / "historico" / "sincronia.md"
    if base.exists():
        t = base.read_text(encoding="utf-8")
        base.write_text(re.sub(r"^estado: .*$", f"estado: pendente-projeto ({E.data_br(E.hoje_iso())}: atualização para o motor {nova}; "
                               "levar os documentos ao projeto depois do sim)", t, count=1, flags=re.M), encoding="utf-8")
    ver = raiz / "ferramentas" / "verificar.py"
    r = subprocess.run([sys.executable, str(ver)], cwd=raiz, capture_output=True, text=True)
    print(r.stdout)
    print("Aplicado. Falta: prova (verificador verde), \"sim\" do discípulo, merge e espelho no projeto.")
    return r.returncode


# ------------------------------------------------------------------- main


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--escola", help="raiz de outra escola (padrão: este repositório)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("conferir"); s.add_argument("--hoje")
    s = sub.add_parser("gerar"); s.add_argument("--curso"); s.add_argument("--checar", action="store_true")
    s = sub.add_parser("registrar"); s.add_argument("--entrada", required=True, help="arquivo JSON ou - para stdin")
    s.add_argument("--commit", action="store_true")
    s = sub.add_parser("iniciar"); s.add_argument("--curso", required=True); s.add_argument("--titulo", required=True)
    s.add_argument("--trilhas", help="\"Nome completo|Curto;...\" (sem trilhas: curso sem nível)")
    s.add_argument("--modulos", help="\"M1 Nome;M2 Nome\" para a tabela do painel")
    s.add_argument("--diagnostico"); s.add_argument("--data"); s.add_argument("--modulo-atual", dest="modulo_atual")
    s.add_argument("--palavra", default="O primeiro passo no tatame é o mais honesto.")
    s = sub.add_parser("novo-curso"); s.add_argument("--plano", required=True, help="plano do curso em JSON (schema novo-curso)")
    s = sub.add_parser("migrar"); s.add_argument("--curso", required=True); s.add_argument("--forcar", action="store_true")
    s = sub.add_parser("revisao"); s.add_argument("acao", choices=["agendar", "vencidas", "concluir"])
    s.add_argument("--curso", required=True); s.add_argument("--modulo"); s.add_argument("--o-que", dest="o_que")
    s.add_argument("--base"); s.add_argument("--tipos"); s.add_argument("--hoje"); s.add_argument("--id"); s.add_argument("--resultado")
    s = sub.add_parser("avaliacao"); s.add_argument("acao", choices=["abrir", "revelar"])
    s.add_argument("--curso", required=True); s.add_argument("--modulo"); s.add_argument("--tipo"); s.add_argument("--gabarito")
    s.add_argument("--data"); s.add_argument("--id"); s.add_argument("--respostas"); s.add_argument("--correcao")
    s = sub.add_parser("atualizar"); s.add_argument("--template", required=True); s.add_argument("--aplicar", action="store_true")
    args = ap.parse_args()
    raiz = Path(args.escola).resolve() if args.escola else RAIZ
    return {"conferir": cmd_conferir, "gerar": cmd_gerar, "registrar": cmd_registrar, "iniciar": cmd_iniciar, "novo-curso": cmd_novo_curso,
            "migrar": cmd_migrar, "revisao": cmd_revisao, "avaliacao": cmd_avaliacao,
            "atualizar": cmd_atualizar}[args.cmd](args, raiz)


if __name__ == "__main__":
    sys.exit(main())
