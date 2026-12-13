---
name: avaliacao-pre-registrada
description: Abre e revela uma avaliação com gabarito pré-registrado (verificação da aula, D+1, D+7, D+30, prova, prática com nota, exame) na escola do Mestre Pai Mei. Use antes da primeira pergunta de toda avaliação com nota e na revelação.
---

# Avaliação pré-registrada (motor/metodo.md, seção 2)

**Abrir, antes da primeira pergunta:**
1. Escreva o gabarito num arquivo fora do repositório (perguntas, resposta esperada, rubrica 1 · ½ · 0; questão executável já verificada).
2. `python3 ferramentas/escola.py avaliacao abrir --curso <slug> --modulo <M> --tipo <verificacao|d1|d7|d30|prova|...> --gabarito <arquivo>`
3. Mostre o SHA-256 no chat, faça commit e push do `estado/<slug>/avaliacoes.json`. Só então pergunte.

**Durante:** uma pergunta por mensagem, certeza de 1 a 5, correção pelo gabarito.

**Revelar, no fim da mesma conversa:**
1. Escreva `respostas.md` (como o discípulo respondeu) e `correcao.md` (modelo em `motor/modelos.md`).
2. `python3 ferramentas/escola.py avaliacao revelar --curso <slug> --id <id> --respostas <arq> --correcao <arq>`
3. Mostre o gabarito inteiro e o hash conferido; grave tudo num commit só.

O gabarito sumiu (outra conversa): a avaliação vira "sem pré-registro". Nunca reescreva gabarito nem respostas depois do commit.
