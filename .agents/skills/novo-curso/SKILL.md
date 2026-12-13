---
name: novo-curso
description: Cria e instala um curso novo na escola do Mestre Pai Mei (/novo-curso ou "quero um curso novo"). Use para conduzir a entrevista, montar e aprovar a grade e instalar o curso pelo ferramentas/escola.py.
---

# /novo-curso

1. **Arquivos fundamentais:** `motor/` (ou `projeto/motor/`), `criar-curso.md` e `cartucho/`, com `cartucho/escola/`. Faltando algum, pare e ensine a corrigir; nunca use o template ao vivo.
2. **Julgamento (do Mestre):** siga `criar-curso.md`, seções 1 a 4: entrevista obrigatória, uma pergunta por mensagem; perfil deduzido; diagnóstico só se pedido; grade e documentos seguindo os modelos de `cartucho/curso/`; aprovação com o "sim" do discípulo.
3. **Plano:** escreva o JSON do curso (schema `ferramentas/schemas/novo-curso.schema.json`) com o texto integral dos documentos aprovados; na primeira vez, o bloco `escola` (perfil do discípulo, idioma, regras globais).
4. **Gravação (do script):** num ramo `curso/<slug>`, confira os PRs abertos no GitHub (o script não vê) e rode `python3 ferramentas/escola.py novo-curso --plano <plano.json>`.
5. Verificador verde, commit com `Versao: <slug>-grade-v1.0`, PR e merge, espelho no projeto (`motor/versionamento.md`, seção 8.6).
6. Na primeira vez, entregue no chat o `.saida/instrucoes-do-projeto.txt` e diga onde colar. O script também cria o `AGENTS.md` (regras do repositório para qualquer agente) e o `CLAUDE.md` (só o import), se faltarem.

Recusas do script (slug em uso, seção faltando, marcador `{{…}}` sobrando) se corrigem no plano, nunca à mão nos arquivos.
