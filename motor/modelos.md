# Modelos de registro

> **Status: NORMA.** Motor v0.1, 06/12/2026.

## Cabeçalho de status (todo documento)

```text
> **Status: NORMA | REGISTRO | HISTÓRICO | PROPOSTA.** <versão em que o documento mudou por último, ou data>. <uma linha sobre o papel do documento>
```

## Bloco REGISTRO (fim de cada sessão de estudo)

```text
REGISTRO — <dd/mm/aaaa>
Módulo: <código — nome>
Visto: <tópicos>
Pré-teste: <temas perguntados antes de ensinar; sem nota>
Lacunas: <erros em conteúdo já ensinado; "(confiante)" quando a certeza foi 4 ou 5>
Prova: <nota>/10 · Práticas: <resultado de cada prática com nota>
Avaliação: <avaliacoes/<módulo>/<pasta> · SHA-256 <8 primeiros caracteres> | sem pré-registro>
Certeza: erro confiante <n>/<respostas com certeza 4 ou 5> · acertos frágeis <n>
Carga: <leve | certa | pesada>
Nível: <só quando algo mudou: exame liberado, subida, "em observação">
Próxima revisão: <datas>
```

## Arquivo de módulo (`registro/modulos/<código>-<nome>.md`)

Seções, nesta ordem:

1. Cabeçalho: status do documento (REGISTRO), status do módulo, data de início, tentativas de gate, link da conversa, mudanças de método que entraram com o módulo em andamento (com data).
2. Gate: tabela com critério, mínimo, resultado e data. Cada nova tentativa ganha uma linha, com data. Logo abaixo, a recorreção às cegas: data, avaliação sorteada, nota original, nota da recorreção. Nunca criar arquivo novo para refazer módulo.
3. Leitura: o que foi lido e o que falta.
4. Sessões: uma subseção por sessão, com data, o que foi visto, o pré-teste, as correções dadas, a pasta da avaliação, a taxa de erro confiante e a carga.
5. Práticas: resultado de cada prática; no dojo selvagem, a IA usada, os defeitos relevantes de temas já ensinados, os encontrados, os falsos positivos graves e a porcentagem.
6. Onde acertou.
7. Onde errou / precisa reforçar (só lacunas; marca "confiante" quando for o caso).
8. A ensinar (erros de pré-teste, sem nota; marca "confiante" quando for o caso).
9. Recuperações pendentes (checkboxes), incluindo os acertos frágeis.
10. Revisões espaçadas: D+1, D+7, D+30, com data e resultado.

## Painel (`registro/progresso.md`)

Seções: onde estamos (com a linha "Nível: <trilha> N · <trilha> N"); tabela de módulos (status, prova, práticas, datas das tentativas, link); visão geral (forte em; lacunas abertas com origem, última checagem e marca "confiante"; temas a ensinar, com origem e módulo onde serão ensinados; lacunas fechadas); agenda de revisão; só os 3 últimos REGISTROs.

## Nível (`registro/nivel.md`)

Seções: para cada trilha, nível atual (desde quando e qual evidência justificou), checklist do próximo nível (critério, status ✅/❌/⏳, evidência e data), previsão, "em observação" quando houver; pontos fortes que não sobem nível; histórico de subidas e exames.

## Anúncio de nível (no chat, no fim da sessão)

```text
🥋 NÍVEL — <trilha>
<Exame liberado | Subiu para N — <nome> | Em observação>
Por quê: <critérios cumpridos, com a evidência>
Próximo: <o que falta para o nível seguinte>
```

## Avaliação pré-registrada (repositório: `avaliacoes/<módulo>/<aaaa-mm-dd>-<tipo>/`)

Tipos: `verificacao`, `d1`, `d7`, `d30`, `prova`, `dojo`, `selvagem`, `explicacao`, `diagnostico`, `exame`, mais os que o cartucho criar. Módulo em minúsculas. No dojo, cada defeito plantado é um item (D1, D2…); no dojo selvagem, o gabarito é a lista de defeitos relevantes do Mestre.

`gabarito.md`, escrito antes da primeira pergunta; não muda depois do commit:

```text
# Gabarito — <módulo> — <tipo> — <dd/mm/aaaa>

## Q1
Pergunta: <texto exato, como será feita>
Resposta esperada: <...>
Rubrica: 1 = <critério> · ½ = <critério> · 0 = <critério>
Verificado: <ambiente e resultado, quando houver execução>

nonce: <32 caracteres hexadecimais aleatórios>
```

`respostas.md`, as respostas como o discípulo escreveu; não muda depois do commit:

```text
## Q1
Certeza: <1 a 5>
Resposta: <texto do discípulo>
```

`correcao.md`, onde entra tudo o que vier depois:

```text
SHA-256 do gabarito: <hash>, mostrado no chat antes da primeira pergunta e conferido na revelação

| Item | Nota | Certeza | Marca | Comentário |
|---|---|---|---|---|
| Q1 | <1, ½ ou 0> | <1 a 5> | <erro confiante | acerto frágil | —> | <...> |

Total: <n>/<m> · Erro confiante: <n>/<respostas com certeza 4 ou 5> · Acertos frágeis: <n>
Contestações: <item, argumento, decisão>
Erros do gabarito: <item, correção>
Recorreção às cegas: <data, nota, divergência por item>
```

Mensagem do commit:

```text
Avaliação: <módulo> <tipo> <dd/mm/aaaa>

SHA-256 do gabarito: <hash>
Nota: <n>/<m> · Erro confiante: <n>/<m>
```

## Linha do changelog do curso (`historico/mudancas.md`)

```text
| <dd/mm/aaaa> | <artefato e versão: motor vX, instruções vY, grade vZ> | <a mudança em uma linha> | <commit: hash, ou a linha "Versao: ..." do commit que fecha a versão> |
```

## Mensagem do commit de foto

```text
Foto do projeto: <resumo em uma linha>

O quê: <mudanças>
Por quê: <motivo, quem pediu, número da sugestão>
Documentos tocados: <lista>
Validação: <quando aplicável: instruções coladas conferidas seção a seção>

Versao: <instrucoes-vX ou grade-vY; só no commit que fecha uma versão>
```

## Item de sugestão (`registro/sugestoes.md`)

```text
| <nº> | <data> | <ideia> | <aberta | aplicada | recusada | adiada> | <motivo ou versão em que entrou> |
```
