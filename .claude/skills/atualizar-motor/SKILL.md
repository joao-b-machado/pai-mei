---
name: atualizar-motor
description: Atualiza uma escola do Mestre Pai Mei para uma versão nova do motor do template (/atualizar). Use quando o discípulo pedir o /atualizar ou aceitar o aviso de versão nova.
---

# /atualizar (motor/versionamento.md, seção 9.3)

1. Ponto de restauração: commit e push da escola como está; anote o hash no changelog do curso como `escola-antes-<versão>`.
2. Clone o template e simule: `python3 <template>/ferramentas/escola.py --escola <escola> atualizar --template <template>`. Leia as linhas do `CHANGELOG.md` do template entre as duas versões e resuma a compatibilidade. No meio de um módulo, migração só com pedido expresso.
3. Num ramo `atualizacao/<versão>`: o mesmo comando com `--aplicar`.
4. Prova: `python3 ferramentas/verificar.py` e `python3 -m unittest discover -s ferramentas/testes` verdes; diferença lado a lado com o ponto de restauração.
5. Só com o "sim" do discípulo: merge, linha no changelog do curso, espelho no projeto e, se o roteador mudou, o `instrucoes-do-projeto.txt` pronto para colar.

Falhou algo: descarte o ramo. A escola fica como estava.
