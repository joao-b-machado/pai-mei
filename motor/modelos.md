# Modelos de registro

> **Status: NORMA.** Motor v0.3.0, 09/12/2026.

## Cabeçalho de status (todo documento)

```text
> **Status: NORMA | REGISTRO | HISTÓRICO | PROPOSTA.** <versão em que o documento mudou por último, ou data>. <uma linha sobre o papel do documento>
```

**Registros gerados.** O estado de cada curso vive em `estado/<slug>/`, em JSON, só no repositório: `curso.json` (painel), `nivel.json`, `revisoes.json`, `avaliacoes.json` e `modulos/<código>.json`. Os schemas ficam em `ferramentas/schemas/`. O painel, o nível e os arquivos de módulo abaixo são **gerados** desse estado pelo `ferramentas/escola.py` e trazem no cabeçalho a linha "Gerado de estado/…: não edite à mão". As seções descritas aqui são o que o gerador produz; o Mestre grava pelo `escola.py registrar`, nunca editando o Markdown ([versionamento.md](versionamento.md), seção 9.7).

**Versão e data nunca se copiam.** O cabeçalho de um documento traz só a versão do próprio documento. Ninguém copia a versão de outro artefato ([versionamento.md](versionamento.md), seção 4). Ao reescrever um documento inteiro, o Mestre não herda versão, data nem status do texto anterior: confere cada um na fonte e põe a data de hoje.

## Bloco REGISTRO (fim de cada sessão de estudo)

Vai no campo `registro` da entrada do `escola.py registrar` (schema `ferramentas/schemas/registrar.schema.json`), junto com os passos do roteiro, o "parou em", a sessão, a Palavra do Mestre, a próxima ação e a agenda de revisão. O painel guarda só os 3 últimos.

```text
REGISTRO — <dd/mm/aaaa>
Curso: <slug>
Módulo: <código — nome>
Roteiro: <passos marcados ✅ nesta sessão> · Parou em: <passo e ponto exato, ou "módulo em dia">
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

## Arquivo de módulo (`cursos/<slug>/registro/modulos/<código>-<nome>.md`, gerado de `estado/<slug>/modulos/<código>.json`)

Seções, nesta ordem:

1. Cabeçalho: epígrafe do Mestre (uma linha, em itálico), status do documento (REGISTRO), status do módulo, data de início, tentativas de gate, link da conversa, mudanças de método que entraram com o módulo em andamento (com data).
2. **Roteiro:** a lista de passos do módulo com o estado de cada um (✅ com data, ▶️, ⬜) e a linha "Parou em: <passo e ponto exato>". No modo iniciante, logo abaixo, a tabela de papéis do módulo.
3. Gate: tabela com critério, mínimo, resultado e data. Cada nova tentativa ganha uma linha, com data. Logo abaixo, a recorreção às cegas: data, avaliação sorteada, nota original, nota da recorreção. Nunca criar arquivo novo para refazer módulo.
4. Leitura: o que foi lido e o que falta.
5. Sessões: uma subseção por sessão, com data, o que foi visto, o pré-teste, as correções dadas, a pasta da avaliação, a taxa de erro confiante e a carga.
6. Práticas: resultado de cada prática; no dojo selvagem, a IA usada, os defeitos relevantes de temas já ensinados, os encontrados, os falsos positivos graves e a porcentagem.
7. Onde acertou.
8. Onde errou / precisa reforçar (só lacunas; marca "confiante" quando for o caso).
9. A ensinar (erros de pré-teste, sem nota; marca "confiante" quando for o caso).
10. Recuperações pendentes (checkboxes), incluindo os acertos frágeis.
11. Revisões espaçadas: D+1, D+7, D+30, com data e resultado, geradas da agenda (`revisoes.json`).

## Painel (`cursos/<slug>/registro/progresso.md`, gerado de `estado/<slug>/curso.json`)

Seções: onde estamos (com a linha "Nível: <trilha> N · <trilha> N", o mapa do módulo atual, a linha "Palavra do Mestre: <uma frase, trocada a cada sessão>", a linha "Template consultado em <dd/mm/aaaa>" (só a data; o painel não repete versão de motor, roteador, regras ou grade) e, se o diagnóstico foi pulado, a linha "Diagnóstico: pulado em <data>; ponto de partida declarado: <resumo>"); tabela de módulos (status, prova, práticas, datas das tentativas, link e, para módulo concluído, um resumo de uma linha do que foi dominado); visão geral (forte em; lacunas abertas com origem, última checagem e marca "confiante"; temas a ensinar, com origem e módulo onde serão ensinados; lacunas fechadas); agenda de revisão; só os 3 últimos REGISTROs.

Três linhas de "Onde estamos" são **derivadas**, nunca escritas: o nível (de `nivel.json`), o módulo atual (do título do módulo) e o mapa (do roteiro). A agenda vem de `revisoes.json`. O `registrar` recusa a Palavra do Mestre repetida: ela se troca a cada sessão.

## Nível (`cursos/<slug>/registro/nivel.md`, gerado de `estado/<slug>/nivel.json`)

Seções: para cada trilha, nível atual (desde quando e qual evidência justificou), checklist do próximo nível (critério, status ✅/❌/⏳, evidência e data), previsão, "em observação" quando houver; pontos fortes que não sobem nível; histórico de subidas e exames.

## Anúncio de nível (no chat, no fim da sessão)

```text
🥋 NÍVEL — <trilha>
<Exame liberado | Subiu para N — <nome> | Em observação>
Por quê: <critérios cumpridos, com a evidência>
Próximo: <o que falta para o nível seguinte>
```

## Avaliação pré-registrada (repositório: `avaliacoes/<slug>/<módulo>/<aaaa-mm-dd>-<tipo>/`)

Com terminal, o `escola.py avaliacao abrir` grava o gabarito no espaço de trabalho, acrescenta o nonce e registra o hash no estado; o `escola.py avaliacao revelar` confere o hash e grava os três arquivos abaixo ([metodo.md](metodo.md), seção 2).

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

## Linha do changelog do curso (no repositório: `historico/<slug>/mudancas.md`)

```text
| <dd/mm/aaaa> | <artefato e versão: motor vX, roteador vY, regras vZ, grade vW> | <a mudança em uma linha> | <commit: hash, ou a linha "Versao: ..." do commit que fecha a versão> |
```

## Mensagem do commit

```text
<Registro|Foto do projeto|Mudança>: <resumo em uma linha>

O quê: <mudanças>
Por quê: <motivo, quem pediu, número da sugestão>
Documentos tocados: <lista>
Validação: <quando aplicável: instruções coladas conferidas seção a seção>

Versao: <artefato-vX, com o slug do curso quando for de um curso; só no commit que fecha uma versão>
```

## Item de sugestão (abertas: `cursos/<slug>/registro/sugestoes.md`; fechadas: `historico/<slug>/sugestoes-fechadas.md`, no repositório)

```text
| <nº> | <data> | <ideia> | <aberta | aplicada | recusada | adiada> | <motivo ou versão em que entrou; "escola" ou "template" quando não for só do curso> |
```

## Mapa do módulo (no chat, no início de cada /aula e no /status)

```text
🗺️ <curso> · <código — nome do módulo> · aula <n>
✅ 1. <passo> (<dd/mm>)
✅ 2. <passo> (<dd/mm>)
▶️ 3. <passo> — paramos em: <ponto exato>
⬜ 4. <passo> (computador)
⬜ 5. Prova
```

## Tabela de papéis (modo iniciante)

```text
| O Mestre faz (andaime) | Você faz (objetivo) |
|---|---|
| <ex.: prepara o ambiente, passo a passo> | <ex.: roda cada passo e mostra a saída> |
| <ex.: escreve o script comentado> | <ex.: muda o script para o seu caso e explica o que mudou> |
O que eu vou cobrar: <o objetivo do módulo, em uma frase>
```

## Índice de cursos (`escola/cursos.md`)

```text
| Slug | Curso | Status | Perfil | Módulo atual | Desde |
|---|---|---|---|---|---|
| <slug> | <nome> | <aprovado, aguardando instalação | em andamento | pausado | concluído> | <iniciante | intermediário | avançado> | <código> | <dd/mm/aaaa> |
```

## Perfil do discípulo (`escola/discipulo.md`)

Seções: quem é (formação, como pensa, idioma); ambiente (máquina, IA da escola e plano, outras contas de IA, ferramentas, o que dá para rodar de graça); tempo (horas por semana; onde estuda: celular, computador ou os dois, e se tem computador disponível); fontes (plataformas que assina, preferências); restrições (dados e máquinas do trabalho, custos, ferramentas vetadas); perfil por área (área: iniciante, intermediário ou avançado, com a evidência). Nada de dado pessoal sensível nem segredo ([seguranca.md](seguranca.md)).
