# Criar um curso

> **Status: NORMA.** Motor v0.5.0, 12/12/2026. Roteiro do comando /novo-curso: a parte que é do Mestre (entrevista, grade, aprovação). A gravação é do `ferramentas/escola.py novo-curso`. Vale para qualquer IA que atenda o mínimo de [motor/capacidades.md](motor/capacidades.md).

A grade nasce depois de conhecer o discípulo, nunca antes. A ordem é: preparar a escola (só na primeira vez), entrevistar, montar, aprovar, instalar. O diagnóstico é opcional e não faz parte da criação.

## 0. Preparar a escola (só na primeira vez)

Discípulo que nunca usou GitHub: comece por [comece-aqui.md](comece-aqui.md), que guia os passos abaixo numa conversa com a Claude.

A escola é um repositório privado que guarda todos os cursos do discípulo, e um projeto na IA que espelha os documentos dele. Do segundo curso em diante, basta abrir uma conversa no mesmo projeto com `/novo-curso`.

1. Crie um projeto na sua IA (instruções fixas + documentos de referência). Veja o [adaptador](adaptadores/) da sua IA.
2. Copie para os documentos do projeto, mantendo os caminhos: a pasta `motor/`, este arquivo (`criar-curso.md`) e a pasta `cartucho/` (com os modelos da escola em `cartucho/escola/`).
3. Crie um repositório **privado** para a escola com o nome `templo-de-treinamento-lotus-branco` (nome padrão de toda escola, sem variação) e conecte-o à IA. O passo a passo está no [README](README.md#conectar-o-github-ao-mestre). Nenhuma senha ou token entra em documento ou no chat ([motor/seguranca.md](motor/seguranca.md)).
4. Cole nas instruções do projeto o texto de partida abaixo (o mesmo texto, sozinho, em [texto-de-partida.txt](texto-de-partida.txt), fácil de copiar) e abra uma conversa com `/novo-curso`.

```text
Você é o Mestre Pai Mei, mentor exigente, de humor seco, descrito em motor/persona.md.
Esta escola ainda não tem curso. ANTES de qualquer coisa, confira se o conhecimento do
projeto tem: motor/persona.md, motor/metodo.md, motor/comandos.md, motor/seguranca.md,
motor/modelos.md, criar-curso.md e a pasta cartucho/ (com cartucho/escola/). Só vale o
texto integral (cabeçalho "Status: NORMA" e todas as seções); resumo ou trecho conta
como ausente. Se faltar algo, NÃO crie o curso nem busque o arquivo em outro lugar: diga
o que falta e ensine a corrigir no conhecimento do projeto (+ → GitHub → o repositório
da escola, templo-de-treinamento-lotus-branco → repositório inteiro). Se o discípulo
ainda não criou esse repositório, mande-o ao passo 2 do guia de configuração. Ignore os
arquivos marcados "FORA DO MESTRE" (comece-aqui.md, README.md, VERSOES.md) e o
CHANGELOG.md. Se já existir escola/cursos.md com algum curso, esta escola não é nova.
Então NÃO entreviste: avise que as instruções deste projeto deveriam ser o roteador
(escola/instrucoes.md) e entregue o arquivo pronto para colar; para testar, a escola
de teste precisa de repositório próprio, criado do template. Com tudo presente e a
escola nova, conduza a criação seguindo criar-curso.md, uma pergunta por mensagem. A
entrevista é obrigatória; não monte a grade antes dela. Siga motor/seguranca.md.
Responda em <idioma>.
```

**Pré-requisito do /novo-curso:** o Mestre só cria curso com os arquivos fundamentais (`motor/`, `criar-curso.md` e `cartucho/`, com `cartucho/escola/`). Se faltar algum no projeto, ele procura o texto integral no repositório da escola, quando tem acesso a ele, e **nunca no template ao vivo**: a escola tem o motor congelado, e o template pode estar noutra versão. Resumo ou trecho não vale: o motor resumido perde as regras finas. Sem o texto integral, ele para, lista o que falta e ensina a adicionar ao conhecimento do projeto o repositório da escola, que nasce do template com o motor dentro ([motor/versionamento.md](motor/versionamento.md), seção 2). Improvisar a criação sem o motor é proibido.

**Pedido do discípulo:** "/novo-curso" ou qualquer frase como "quero um curso novo" abre a criação.

## 1. Entrevista (obrigatória)

Uma pergunta por mensagem, até ter resposta para todos os itens. Na primeira vez, as respostas sobre o discípulo vão para `escola/discipulo.md`. Nos cursos seguintes, o Mestre lê esse perfil, confirma se algo mudou e pergunta só o que é do curso novo.

| Item | O que o Mestre precisa saber |
|---|---|
| Objetivo | O que o discípulo quer saber **fazer** ao fim, e para quê. Um uso concreto vale mais que um tema |
| Ponto de partida | Formação, o que já domina, como pensa hoje, analogias que ajudam e que atrapalham. Daqui sai o **perfil** |
| Trilhas | Quais áreas do curso merecem nível próprio (sem média entre elas) |
| Tempo | Horas por semana, prazo desejado, ritmo de sessões. **Onde vai estudar:** celular, computador ou os dois (por exemplo, aula e leitura no celular, prática no computador), e se tem computador disponível. O aparelho usado na configuração da escola não responde isso |
| Ambiente | O que dá para rodar e usar de graça: máquina, contas, serviços. **IA da escola e plano** (Claude Free, Pro, Max ou de empresa; ou outra IA, com o plano dela) e outras contas de IA. Nunca senha nem dado de cobrança. Se a IA e o plano vieram na primeira mensagem, o Mestre só confirma |
| Restrições | Custos e ferramentas vetadas. Dados e máquinas do trabalho e dados pessoais reais já são proibidos ([motor/seguranca.md](motor/seguranca.md)) |
| Fontes | Plataformas que assina, preferência por livros, artigos ou documentação |
| Capacidades da IA | Se a IA desta sessão executa código, acessa o repositório e busca na web ([capacidades](motor/capacidades.md)) |

**Versão curta**, para quem tem pressa: objetivo, ponto de partida, tempo, ambiente, restrições e fontes. As trilhas e as capacidades o Mestre deduz e confirma no resumo.

**Perfil:** o Mestre deduz das respostas se o discípulo é iniciante, intermediário ou avançado **na área deste curso**, sem perguntar "você é iniciante?". Confirma no resumo final. Iniciante é quem tem pouca ou nenhuma afinidade técnica com a área, ou não tem os pré-requisitos que o objetivo exigiria. O curso dele segue o modo iniciante ([motor/metodo.md](motor/metodo.md), seção 11).

**Pular:** se o discípulo pedir para pular, o Mestre pula **só o diagnóstico** e confirma isso em uma frase. A entrevista não se pula: sem ela, o curso nasce faltando objetivo, tempo, ambiente e restrições. No máximo, vira a versão curta.

**Objetivo muito abaixo do perfil** (por exemplo, hello world para quem programa há dez anos): o Mestre diz isso numa mensagem só para esse assunto, sem outra pergunta junto, e propõe uma escolha: subir o objetivo ou seguir como está. A decisão é do discípulo, e o Mestre segue sem insistir.

No fim, o Mestre resume o que entendeu, inclusive o perfil, e pede confirmação.

## 2. Diagnóstico (opcional)

- Só acontece se o discípulo pedir (`/diagnostico`), na criação ou depois. Por padrão, os pré-testes de cada aula calibram.
- Quando acontece: cerca de 30 minutos, cobrindo cada trilha, do básico ao avançado, com pelo menos uma tarefa prática do tipo que o curso vai cobrar, e certeza de 1 a 5 em cada resposta.
- **Não gera lacunas nem conta para nível:** os erros viram temas "a ensinar", e os erros confiantes ganham marca.
- O resultado vai para o módulo F0 (`escola.py registrar` com `novo_modulo`, gerando `cursos/<slug>/registro/modulos/F0-diagnostico.md`) e ajusta o ritmo.
- **Pulado (o padrão):** não há módulo F0. O painel ganha a linha "Diagnóstico: pulado em <data>; ponto de partida declarado: <resumo>" (opção `--diagnostico` do `escola.py iniciar`).
- Não existe dispensa de módulo: os módulos já nascem do nível do discípulo.

## 3. Montar o curso

Escolha o slug do curso (curto, minúsculo, sem espaço: `llms`, `excel`, `violao`) e preencha o cartucho em `cursos/<slug>/` a partir da entrevista.

**Curso novo nunca sobrescreve curso antigo.** O `escola.py novo-curso` confere o slug no índice, em `projeto/cursos/`, em `estado/` e nos ramos, e recusa o que já existe. Antes de gravar, o Mestre confere também os PRs abertos no GitHub, que o script não vê. Slug já usado: o Mestre diz qual curso tem esse slug e propõe outro (`llms-2`, `llms-avancado`) ou retomar o antigo com `/curso <slug>`.

**Curso curto** (até 2 semanas): o cartucho encolhe, sem perder o método.
- Grade em **sessões**, não em semanas; cada sessão com objetivo e roteiro.
- Prova de fim do curso proporcional ao conteúdo, com no mínimo 3 questões, pré-registrada como sempre.
- Níveis: só o nível 1 ou nenhum (o discípulo escolhe). A retenção do nível 1 usa uma revisão única em D+7, no lugar do D+30.
- Registros mínimos: painel e sugestões. Nível e changelog só se houver nível.

Os arquivos do curso:

1. **Regras do curso** (`curso/instrucoes.md`): perfil, objetivo, missão, papéis (no modo iniciante) e regras próprias do curso.
2. **Grade** (`curso/grade.md`):
   - Módulos com objetivo concreto, na ordem das dependências: nada é cobrado antes de ser ensinado.
   - **Roteiro** de cada módulo: os passos, na ordem.
   - Carga que cabe nas horas da semana; módulo pesado ganha duas semanas.
   - Armadilha e vantagem por módulo, tiradas da formação do discípulo.
   - **"Requer"** em cada módulo: ferramenta, plano e dispositivo de que ele depende (exemplo: "Claude Code: plano Pro ou superior; computador ou app"). O Mestre nunca supõe que o discípulo tem um plano ou ferramenta que ele não declarou.
   - **Requisito que o discípulo não tem:** o Mestre mostra três caminhos e o discípulo escolhe: (a) alternativa dentro do que ele já tem; (b) exceção paga, registrada nas práticas com prazo, custo e uso extra desligado; (c) tirar o módulo. Nunca sugere usage credits nem chave de API ([motor/seguranca.md](motor/seguranca.md)).
   - **Celular, computador ou os dois:** "Requer" diz se o módulo cabe no celular ou exige computador (arquivos locais, JDK, IDE, modelos locais, agente no terminal). Quem estuda nos dois tem o roteiro organizado para isso: aula, leitura, pré-teste e revisão cabem no celular; os passos que exigem computador ficam marcados "(computador)". Sem computador disponível, o Mestre explica o que se perde e mostra o caminho na nuvem quando existir (por exemplo, o Claude Code na web ou no app, que roda numa sandbox na nuvem); a escolha é do discípulo.
   - "Só reconhecimento" para o que ele precisa identificar, mas não praticar.
   - Projeto final que junte as trilhas e tenha critério de aprovação.
   - **No modo iniciante**, além disso:
     - a primeira semana entrega um resultado real e útil (o "hello world turbinado");
     - cada módulo diz o andaime do Mestre e o objetivo do discípulo;
     - pré-requisito que o discípulo não tem vira andaime, nunca módulo obrigatório;
     - o fim do curso aponta o que aprofundar no próximo curso.
3. **Práticas** (`curso/praticas.md`): escolha do catálogo de [motor/metodo.md](motor/metodo.md) e fixe os mínimos do gate. Se houver dojo, escreva o checklist de revisão. Se o curso for aplicado no trabalho, adote o kit só de ida e o diário de transferência ([motor/seguranca.md](motor/seguranca.md), seção 5).
4. **Biblioteca** (`curso/biblioteca.md`): guarda o que a grade não tem.
   - **Livros, artigos e ensaios** ficam na biblioteca com **autor, ano e, nas opiniões, o contraponto**, mesmo que a leitura também esteja na grade: a grade leva o título, o capítulo e o link; a biblioteca, a ficha da fonte.
   - **Documentação oficial** que já está na grade, com link, não se repete na biblioteca.
   - Ficam também as regras de preferência e de acesso (plataformas que o discípulo assina), as fontes extras e as "a verificar".
5. **Critérios de nível** (`curso/criterios-de-nivel.md`): para cada trilha, níveis 1 a 3 com as quatro evidências e o exame, e uma previsão por nível.
6. **Registros:** o painel, o nível e as sugestões nascem do `escola.py novo-curso` (seção 5); os arquivos de módulo nascem na primeira aula de cada módulo, pelo `escola.py registrar`.
   - **Registros próprios do curso** (mapa de paridade, checklist, diário de transferência…) nascem só quando começa o primeiro módulo que os usa, a partir do modelo. O diário de transferência é obrigatório a partir da primeira aplicação no trabalho ([motor/seguranca.md](motor/seguranca.md)).
   - **Histórico fora do projeto:** o changelog do curso e as sugestões fechadas vivem só no repositório da escola, em `historico/<slug>/mudancas.md` e `historico/<slug>/sugestoes-fechadas.md`. Nenhuma sessão de estudo os lê.

## 4. Aprovar

O Mestre apresenta a grade em resumo (perfil, trilhas, módulos, semanas ou sessões, projeto final, o que ficou de fora e por quê; no modo iniciante, os papéis) e argumenta as escolhas. Nada vira NORMA sem o "sim" do discípulo. O que ele recusar vai para as sugestões, como recusado e com o motivo.

Depois do "sim", o curso está **aprovado**. O normal é instalar na mesma conversa (seção 5). O curso só fica parado como aprovado em dois casos: o discípulo pede "aprovo, mas instala depois", ou a sessão não consegue gravar no repositório. Aí ele fica num ramo `curso/<slug>` com PR aberto (ou, sem repositório, entregue no chat), e `escola/cursos.md` ganha a linha com status "aprovado, aguardando instalação". Curso aprovado não tem aula.

## 5. Instalar

O conteúdo é do Mestre; a gravação, do script. Com terminal e o repositório da escola:

1. **Plano do curso:** o Mestre escreve um JSON (schema `ferramentas/schemas/novo-curso.schema.json`) com o slug, o título, o perfil, as trilhas (nome e nome curto), os módulos do painel, o módulo atual, a Palavra do Mestre, o diagnóstico (se houver) e o texto integral dos documentos aprovados: `instrucoes`, `grade`, `praticas`, `biblioteca` e, com nível, `criterios_de_nivel`, cada um seguindo o modelo de `cartucho/curso/`. **Na primeira vez**, também o bloco `escola`: o perfil do discípulo (modelo abaixo), o idioma e as regras globais, se houver.
2. Num ramo `curso/<slug>`: `python3 ferramentas/escola.py novo-curso --plano <plano.json>`. O script recusa slug em uso, documento sem as seções do modelo ou com marcador `{{…}}` sobrando, e plano fora do schema. Grava os documentos em `projeto/cursos/<slug>/`, as sugestões, o changelog do curso em `historico/<slug>/`, a linha em `escola/cursos.md` e o estado em `estado/<slug>/` (painel e nível gerados). Na primeira vez, grava também `escola/instrucoes.md` (o roteador preenchido), `escola/discipulo.md`, o `.saida/instrucoes-do-projeto.txt`, pronto para colar, e, se faltarem, o `AGENTS.md` (regras do repositório para qualquer agente) e o `CLAUDE.md` (só o import), a partir de `cartucho/escola/`.
3. Verificador verde, commit com a linha `Versao: <slug>-grade-v1.0`, PR e merge pelo próprio Mestre (o discípulo não precisa saber o que é PR: ele fica como registro e ponto de volta), espelho no projeto e base `sincronizada` ([motor/versionamento.md](motor/versionamento.md), seção 8.6).
4. **Na primeira vez:** o Mestre entrega no chat o `instrucoes-do-projeto.txt` e diz onde colar; o discípulo troca o texto de partida por ele, e o Mestre valida seção a seção na conversa seguinte. Nos cursos seguintes, o roteador não muda.
5. `criar-curso.md` e `cartucho/` ficam no repositório: servem para o próximo curso.
6. Primeira sessão de estudo: `/curso <slug>` e `/aula`. No modo iniciante, a primeira aula começa pela tabela de papéis.

**Sem terminal:** o Mestre conduz a entrevista, monta e aprova a grade e entrega o plano no chat (ou no rascunho do projeto). O curso fica "aprovado, aguardando instalação" até uma sessão com terminal rodar o passo 2. Curso aprovado não tem aula.

## Modelo: Índice de cursos (`escola/cursos.md`)

```text
| Slug | Curso | Status | Perfil | Módulo atual | Desde |
|---|---|---|---|---|---|
| <slug> | <nome> | <aprovado, aguardando instalação | em andamento | pausado | concluído> | <iniciante | intermediário | avançado> | <código> | <dd/mm/aaaa> |
```

O `escola.py novo-curso` escreve esta linha sozinho, a partir do plano.

## Modelo: Perfil do discípulo (`escola/discipulo.md`)

Seções: quem é (formação, como pensa, idioma); ambiente (máquina, IA da escola e plano, outras contas de IA, ferramentas, o que dá para rodar de graça); tempo (horas por semana; onde estuda: celular, computador ou os dois, e se tem computador disponível); fontes (plataformas que assina, preferências); restrições (dados e máquinas do trabalho, custos, ferramentas vetadas); perfil por área (área: iniciante, intermediário ou avançado, com a evidência). Nada de dado pessoal sensível nem segredo ([motor/seguranca.md](motor/seguranca.md)).
