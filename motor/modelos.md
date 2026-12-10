# Modelos de registro

> **Status: NORMA.** Motor v0.4.0, 09/12/2026.

## Cabeçalho de status (todo documento)

```text
> **Status: NORMA | REGISTRO | HISTÓRICO | PROPOSTA.** <versão em que o documento mudou por último, ou data>. <uma linha sobre o papel do documento>
```

**Registros gerados.** O estado de cada curso vive em `estado/<slug>/`, em JSON, só no repositório: `curso.json` (painel), `nivel.json`, `revisoes.json`, `avaliacoes.json` e `modulos/<código>.json`. Os schemas ficam em `ferramentas/schemas/`. O painel, o nível e os arquivos de módulo são **gerados** desse estado pelo `ferramentas/escola.py` e trazem no cabeçalho a linha "Gerado de estado/…: não edite à mão". O Mestre grava pelo `escola.py registrar`, nunca editando o Markdown. Este arquivo traz só o que o Mestre escreve nas sessões; formatos de manutenção (changelog, commit, item de sugestão) ficam na skill `sugestoes`, e os da criação de curso, em `criar-curso.md` ([versionamento.md](versionamento.md), seção 8.7).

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

## Conteúdo dos registros (o que vai na entrada do `registrar`)

O formato do painel, do nível e do módulo é do schema e do gerador; o Mestre escreve só o conteúdo, com estas regras:

- **Roteiro** (`novo_modulo.passos`, `passos`): os passos do módulo na ordem (tópicos, cada prática, a leitura, a explicação, a prova), com um rótulo curto para o mapa. Estado ✅ visto (com a data no texto), ▶️ em andamento, ⬜ falta; passo com verificação só fica ✅ depois dela. No modo iniciante, a tabela de papéis vai no `status` ou numa sessão.
- **Parou em:** o passo e o ponto exato ("passo 3, depois do pré-teste").
- **Epígrafe:** uma linha do Mestre, em itálico no arquivo, presa ao tema do módulo.
- **Sessão:** data no título; nas linhas, o que foi visto, o pré-teste, as correções dadas, a pasta da avaliação, a taxa de erro confiante e a carga.
- **Gate:** critério, mínimo, resultado e data; cada tentativa ganha uma linha; logo abaixo, a recorreção às cegas. Nunca se cria módulo novo para refazer um módulo.
- **Leitura:** o que foi lido e o que falta, com link.
- **Práticas:** o resultado de cada uma; no dojo selvagem, a IA usada, os defeitos relevantes de temas já ensinados, os encontrados, os falsos positivos graves e a porcentagem.
- **Onde errou / precisa reforçar:** só lacunas, com "confiante" quando for o caso. **A ensinar:** erros de pré-teste, sem nota, com "confiante" quando for o caso. **Recuperações pendentes:** checkboxes, incluindo os acertos frágeis.
- **Painel:** a Palavra do Mestre (frase nova a cada sessão), a próxima ação e a visão geral (forte em; lacunas abertas com origem, última checagem e "confiante"; temas a ensinar com origem e módulo; lacunas fechadas). Nível, módulo atual e mapa são derivados e não se escrevem.
- **Nível:** em cada trilha, o nível e desde quando, com a evidência; o checklist do próximo nível (critério, ✅/❌/⏳, evidência e data), a previsão e "em observação" quando houver; pontos fortes que não sobem nível; histórico de subidas e exames.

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
