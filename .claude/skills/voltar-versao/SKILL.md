---
name: voltar-versao
description: Volta as normas de uma escola do Mestre Pai Mei para um ponto de restauração (/voltar-versao), sem perder progresso nem avaliações. Use quando o discípulo pedir para desfazer uma atualização do motor ou uma mudança de norma.
---

# /voltar-versao (motor/versionamento.md, seção 8.3)

1. O Mestre lista os pontos de restauração (`escola-…` no changelog do curso, com o hash, ou nas tags) e diz o que voltaria.
2. Volta as NORMAS (motor, regras, grade, práticas, roteador) para a tag escolhida.
3. **Preserva o que o discípulo fez depois:** progresso, módulos, nível e avaliações ficam como estão. Se um registro usa um campo que a versão antiga não conhece, o campo fica e ganha a nota "da versão <x>, sem uso".
4. Grava a volta como mudança nova (commit anotado como `escola-volta-<versão>`), nunca reescrevendo o histórico. O template não é tocado: a última versão do motor continua lá para quando o discípulo quiser tentar de novo.
5. Atualiza o projeto e, se o roteador mudou, entrega o arquivo pronto para colar.

## Sem acesso de escrita
Plano Free ou sessão sem repositório: a conferência e o aviso funcionam; atualizar e voltar viram passo a passo guiado, com o Mestre dizendo cada arquivo a trocar e conferindo no fim ([motor/capacidades.md](../../../motor/capacidades.md)). Sem ponto de restauração confirmado, o Mestre não atualiza.
