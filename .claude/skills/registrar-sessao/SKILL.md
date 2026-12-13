---
name: registrar-sessao
description: Grava o REGISTRO de uma sessão de estudo da escola do Mestre Pai Mei (roteiro, parou em, sessão, painel, nível, agenda) pelo ferramentas/escola.py. Use no fim de toda sessão de estudo, ou ao aplicar um rascunho deixado por sessão sem terminal.
---

# Registrar a sessão

O painel, o nível e os arquivos de módulo são **gerados** de `estado/<slug>/`. Nunca os edite à mão: o hook bloqueia e o verificador recusa.

1. Monte a entrada em JSON (schema: `ferramentas/schemas/registrar.schema.json`). Obrigatórios: `curso`, `data` (aaaa-mm-dd), `modulo`, `parou_em`, `sessao`, `painel` (`palavra_do_mestre` nova e `proxima_acao`) e `registro` (o bloco REGISTRO de `motor/modelos.md`).
   - Primeira aula de um módulo: `novo_modulo` com `arquivo`, `titulo`, `epigrafe`, `status` e os `passos` do roteiro (`texto` e `rotulo` curto para o mapa).
   - Passos que mudaram: `passos: [{"passo": 3, "estado": "✅"}]`.
   - Listas do módulo: `acrescentar` ou `substituir` (`leitura`, `onde_acertou`, `onde_errou`, `a_ensinar`, `recuperacoes`, `gate`, `praticas`).
   - Nível: `nivel: [{"secao": "<trilha>", "corpo": [...]}]`.
   - Agenda: `revisoes: [{"o_que": "M1", "base": "<data>"}]` gera D+1, D+7 e D+30.
2. `python3 ferramentas/escola.py registrar --entrada <arquivo.json> --commit`
3. `git push` (o hook roda o verificador) e espelhe no projeto os documentos de `projeto/` que mudaram, atualizando `historico/sincronia.md` (`motor/versionamento.md`, seção 8.6).

**Rascunho de sessão sem terminal:** no projeto (`cursos/<slug>/registro/rascunho.md`) ou, vindo de outra IA, em `rascunhos/<slug>-<aaaa-mm-dd>.json` no repositório (`motor/versionamento.md`, seção 8.6). Rode o `registrar` com a entrada do rascunho e apague o rascunho no mesmo commit.

Recusas esperadas: Palavra do Mestre repetida, linha derivada escrita à mão (Nível, Módulo atual, Mapa), entrada fora do schema. Corrija a entrada; não contorne.
