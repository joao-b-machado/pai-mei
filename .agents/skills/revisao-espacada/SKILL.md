---
name: revisao-espacada
description: Agenda, lista e conclui revisões espaçadas (D+1, D+7, D+30) na escola do Mestre Pai Mei. Use ao fechar um módulo ou aula que gera revisão, no início de sessão para cobrar as vencidas, e ao terminar uma /revisao.
---

# Revisão espaçada (motor/metodo.md, seção 6)

- Agendar (normalmente pelo campo `revisoes` do `registrar`): `python3 ferramentas/escola.py revisao agendar --curso <slug> --modulo <M> --o-que "<o que cobrar>" --base <aaaa-mm-dd> [--tipos D+7]` (curso curto: só D+7).
- Vencidas: `python3 ferramentas/escola.py revisao vencidas --curso <slug>`. Cobre antes de conteúdo novo, começando pelas lacunas confiantes e pelos acertos frágeis. Em /sugestoes, só avise.
- Concluir: `python3 ferramentas/escola.py revisao concluir --curso <slug> --id <id> --resultado "<nota e marcas>"`.

A revisão com nota é uma avaliação pré-registrada (skill avaliacao-pre-registrada). A agenda do painel e a seção do módulo são geradas.
