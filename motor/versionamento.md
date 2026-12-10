# Versionamento e mudanças

> **Status: NORMA.** Motor v0.3.0, 09/12/2026. Ler em toda sessão /sugestoes e antes de qualquer mudança no motor, na escola ou num curso.

## 1. Status dos documentos

Todo documento declara o status na primeira linha de citação do cabeçalho, com a versão em que mudou pela última vez.

| Status | O que é | Como o Mestre usa |
|---|---|---|
| NORMA | Regra em vigor | Segue |
| REGISTRO | Estado de um curso (painel, módulos, nível, sugestões) ou da escola (índice de cursos) | Lê e atualiza; não é regra |
| HISTÓRICO | O que já mudou e por quê | Só lê ao mudar o curso ou quando o discípulo pergunta. **Nunca é norma** |
| PROPOSTA | Mudança em discussão | **Não está em vigor.** Só lê em /sugestoes |

Onde houver conflito, valem nesta ordem:
1. as instruções fixas do projeto (o roteador da escola);
2. [seguranca.md](seguranca.md), que nenhum curso afrouxa;
3. as regras do curso ativo (`cursos/<slug>/curso/instrucoes.md`);
4. o resto da NORMA do curso (grade, práticas, critérios);
5. o motor.

Um curso pode restringir ou completar o motor; quando contradiz, diz isso explicitamente. PROPOSTA e HISTÓRICO nunca vencem uma NORMA.

## 2. Estrutura da escola

A escola é um repositório privado com vários cursos, que é a fonte de tudo, e um projeto na IA que espelha os documentos dele. O repositório da escola se chama sempre `templo-de-treinamento-lotus-branco`: o nome é padrão, e os cursos novos entram nele.

```text
motor/                  cópia do motor do template (não editar)
escola/
  instrucoes.md         cópia oficial do roteador (o texto das instruções fixas do projeto)
  discipulo.md          perfil do discípulo, compartilhado por todos os cursos
  cursos.md             índice dos cursos: slug, nome, status, perfil, módulo atual
cursos/<slug>/
  curso/                regras do curso (instrucoes.md), grade, práticas, biblioteca, critérios de nível
  registro/             painel, módulos, nível, sugestões abertas e os registros próprios do curso
```

No repositório da escola: `estado/<slug>/` (o estado de cada curso em JSON, fonte do painel, do nível e dos módulos), `projeto/` (os documentos do projeto, com os mesmos caminhos), `projeto/instrucoes-coladas.md`, `avaliacoes/<slug>/…`, `historico/<slug>/` (changelog do curso e sugestões fechadas, que não ficam no projeto) e o arquivo de regras do agente de terminal na raiz. Escolas anteriores à v0.2.24 podem manter o changelog em `cursos/<slug>/historico/`. Repositórios de laboratório de cada curso ficam à parte, também privados.

**Motor congelado (escolas criadas a partir da v0.2.8):** o repositório da escola nasce do template com **Use this template**, privado. Na raiz ficam a cópia do template na versão do dia (`motor/`, `cartucho/`, `criar-curso.md`, `escola/` com os modelos, `adaptadores/`, `CHANGELOG.md`). Essa cópia é NORMA: ninguém edita, e a versão dela é a primeira linha da tabela (a mais recente) do `CHANGELOG.md` da raiz. O conhecimento do projeto lê esse repositório, e não o template público.
- Os arquivos de `cartucho/`, inclusive os modelos da escola em `cartucho/escola/`, são **modelos** (têm `{{...}}`); a partir da v0.2.24, nenhum modelo ocupa o caminho de um documento real. Os documentos reais da escola e dos cursos ficam em `projeto/` e, os registros, em `estado/`; o projeto da IA os espelha.
- Mesmo caminho em dois lugares: o documento real (em `projeto/` ou no estado) vence o modelo da raiz.
- **Atualizar o motor** e **voltar de versão** seguem a seção 9.
- Escolas anteriores à v0.2.8 guardam a cópia do motor em `projeto/motor/` e continuam valendo assim. Nelas, quem lê o repositório (e não o projeto) encontra os mesmos caminhos sob `projeto/`: `projeto/escola/`, `projeto/cursos/<slug>/`.
- **Um projeto por escola, uma escola por projeto** (única exceção: IA que não aguenta muitos documentos, com um projeto por curso, em [adaptadores/outras-ias.md](../adaptadores/outras-ias.md)). Para testar, crie uma escola de teste: outro repositório, criado do template, e outro projeto. Nunca aponte um projeto de teste para a escola real.

## 3. Fonte da verdade

| Parte | Fonte da verdade | Cópias |
|---|---|---|
| **Motor** | O repositório do template | A escola guarda uma cópia de `motor/`, com a versão no cabeçalho. Ninguém edita a cópia; muda-se no template e atualiza-se a cópia |
| **Escola e cursos** (roteador, perfil, regras, cartucho e registros) | O repositório privado da escola: `estado/` para o estado dos cursos, `projeto/` para os demais documentos | O projeto da IA é **espelho de mão única** do repositório. A única escrita no projeto é o rascunho de uma sessão sem terminal (seção 9.6) |

## 4. Versões

| Artefato | Onde está a versão |
|---|---|
| Motor | `CHANGELOG.md` do template; na escola, só o cabeçalho de `escola/instrucoes.md` (linha "Motor vX") |
| Roteador da escola | Cabeçalho de `escola/instrucoes.md` |
| Regras do curso | Cabeçalho de `cursos/<slug>/curso/instrucoes.md` |
| Grade do curso | Cabeçalho de `cursos/<slug>/curso/grade.md` |

**Versão num lugar só.** Cada número de versão vive só no lugar desta tabela. Nenhum outro documento o copia: painel, regras do curso, arquivos de módulo e o `CLAUDE.md` da escola apontam para a fonte, não repetem o número. Cópia que não existe não envelhece. A exceção é o histórico (changelog do curso, mensagens de commit), que registra a versão aplicada em cada data e não muda depois.

**Motor (0.y.z, antes da v1.0):** o número do meio sobe com funcionalidade nova ou migração; o último, só com correção sem migração. Junte as mudanças: uma versão por sessão de manutenção, não por PR, porque cada versão custa um `/atualizar` em cada escola. O verificador recusa migração que só sobe o último número. Nos artefatos de cada curso (regras, grade):

- **MAJOR:** muda regra, gate, estrutura ou nível.
- **MINOR:** acrescenta conteúdo ou corrige uma contradição sem mudar mínimos de gate ou de nível.
- **PATCH:** corrige texto ou link.

## 5. Matriz de impacto: se mudar X, revisar Y

| Se mudar… | Revisar também |
|---|---|
| Qualquer documento da escola | gravação no repositório e espelho no projeto (seções 8 e 9.6) |
| Motor | CHANGELOG do template; na escola, cópia de `motor/`, cabeçalho do roteador e as sugestões do curso onde a ideia nasceu |
| Roteador da escola | cópia oficial `escola/instrucoes.md`, validação do texto colado, changelog dos cursos afetados |
| Perfil do discípulo | `escola/discipulo.md`; o perfil por curso nas regras de cada curso |
| Regras de um curso | `cursos/<slug>/curso/instrucoes.md`, mapa de documentos do curso, changelog do curso |
| Grade: módulo, roteiro, leitura ou prática | biblioteca, práticas, critérios de nível, arquivo do módulo em andamento, painel, changelog |
| Duração ou ordem dos módulos | mapa da grade, previsões de nível, agenda do painel |
| Critério de nível | critérios de nível, registro de nível, changelog |
| Avaliação (pré-registro, rubrica) | metodo, modelos e as regras do repositório da escola |
| Curso novo, renomeado ou encerrado | `escola/cursos.md`, mapa de documentos do roteador |
| Documento novo, renomeado ou apagado | mapa de documentos, links no painel e nos módulos, comandos |

## 6. Passo a passo de uma mudança

1. Registrar a ideia nas sugestões do curso ativo como **aberta**. Ideia da escola ou do motor vai para as sugestões do curso em que nasceu, marcada "escola" ou "template".
2. Checar se já existe: motor, grade, práticas, sugestões recusadas. Se existir, dizer onde.
3. Discutir: o Mestre argumenta, inclusive contra, e explica o custo.
4. O discípulo decide. Sem aprovação, nada muda.
5. Conferir que o repositório e o espelho estão em dia antes de editar (seção 9.6).
6. Aplicar seguindo a matriz da seção 5. Se a mudança for genérica, ela vai para o motor, no template, e a escola atualiza a sua cópia.
7. Subir a versão do artefato.
8. Registrar: uma linha no changelog do curso e o detalhe na mensagem do commit.
9. Se mudou o roteador:
   - **o Mestre entrega no chat um arquivo pronto para colar** (`instrucoes-do-projeto.txt`), com o texto já sem as linhas de cabeçalho, e diz exatamente onde colar, pelo adaptador da IA ([adaptadores/claude.md](../adaptadores/claude.md), seção "Colar as instruções");
   - opcional: o discípulo copia direto de `escola/instrucoes.md`, a partir do título, sem as duas linhas de cabeçalho;
   - o discípulo apaga o texto antigo inteiro e cola o novo;
   - na conversa seguinte, o Mestre confere primeiro se colaram o documento certo (o roteador começa com "# Escola do Mestre Pai Mei"; as regras de um curso nunca vão para as instruções fixas), depois valida seção a seção contra a cópia oficial e registra a validação na mensagem do commit.
10. Fechar o item nas sugestões (aplicada, recusada ou adiada, com motivo) e movê-lo para `historico/<slug>/sugestoes-fechadas.md`, no repositório. No projeto ficam só as abertas.

## 7. Sessão /sugestoes

- É manutenção, não estudo: não gera REGISTRO de progresso e não cobra revisões, só lembra as vencidas.
- Uma conversa aberta como /sugestoes continua sendo de melhorias até o discípulo pedir estudo.
- **Mudança de NORMA só em sessão com acesso ao repositório.** Sem acesso, a ideia é discutida e registrada como aberta, e aplicada depois.

## 8. Repositório e espelho

- **Onde se grava:** no repositório privado da escola. O estado dos cursos em `estado/<slug>/`, só pelo `ferramentas/escola.py` (seção 9.7); os demais documentos em `projeto/`, com os mesmos caminhos do projeto, mais o texto colado nas instruções fixas (`projeto/instrucoes-coladas.md`). Painel, nível e arquivos de módulo são gerados do estado e nunca se editam à mão.
- **Espelho:** depois de cada push, o Mestre leva ao projeto da IA os documentos de `projeto/` que mudaram e atualiza a base (seção 9.6). O projeto é cópia: o que diverge dele se corrige a partir do repositório.
- **Conferência por hash:** se a ferramenta do projeto devolver o hash do conteúdo gravado, compare com o do arquivo no repositório. É a prova mais barata de que o espelho está igual.
- **Sessão sem acesso ao repositório:** nada muda no projeto além do rascunho (seção 9.6). NORMA, estado e avaliações esperam uma sessão com acesso.
- **Marca de versão:** o commit que fecha uma versão traz na mensagem a linha `Versao: <artefato>-vX`, com o slug do curso quando o artefato é de um curso (por exemplo, `Versao: llms-grade-v2.1`).
- **Avaliações** (`avaliacoes/<slug>/`) são registro nativo do repositório, gravado só depois da revelação pelo `escola.py avaliacao revelar`, e não se reescrevem (o que vier depois vai para `correcao.md`).
- **Recuperação:** qualquer documento volta a qualquer commit. O Mestre lê do repositório, mostra a diferença ao discípulo e, com o aval dele, regrava e espelha.
- **Segredos:** nunca entram no repositório, no estado, em avaliação ou em commit ([seguranca.md](seguranca.md)).

## 9. Conferência, atualização e volta de versão

**Princípio:** o que funciona não quebra. O template nunca reescreve uma versão publicada; a escola só muda de versão com o "sim" do discípulo; toda mudança de versão tem ponto de restauração; progresso e avaliações nunca se perdem.

### 9.1 Versões do template
- Cada versão do motor aponta para um **commit imutável**, listado em `VERSOES.md` na raiz do template; quando houver tag (`v0.2.9`), ela vale o mesmo. Correção sempre sai como versão nova; versão publicada não se move nem se apaga. Qualquer versão antiga continua legível em `https://raw.githubusercontent.com/joao-b-machado/pai-mei/<commit ou tag>/<caminho>`.
- Cada linha do `CHANGELOG.md` do template diz a **compatibilidade**:
  - **total:** só troca os arquivos do motor; nenhum documento de curso muda;
  - **com migração:** lista o que muda nos documentos dos cursos que já existem (campo novo, seção renomeada) e como migrar;
  - **quebra:** exige refazer algo à mão. Só em versão maior (v1.0, v2.0), nunca em correção.
- **Campo novo em registro é sempre "com migração".** Se a versão acrescenta campo obrigatório ao estado (`ferramentas/schemas/`), seção ou linha a um modelo de registro (`motor/modelos.md`, `cartucho/registro/`, `cartucho/curso/`), o `/atualizar` preenche o campo na hora, em todos os cursos. Nada fica "para as próximas sessões": promessa adiada some quando a conversa acaba. O verificador do template recusa versão marcada "total" que mexe em modelo de registro, salvo a nota "(sem campo novo em registro: <motivo>)".
- A versão do motor de cada escola fica num lugar só: o cabeçalho de `escola/instrucoes.md` (linha "Motor vX"), em qualquer escola, criada pelo template ou anterior a ele. O cabeçalho de cada arquivo de `motor/` diz só a versão em que aquele arquivo mudou por último, e o `CHANGELOG.md` copiado na raiz é do template: nenhum dos dois é a versão da escola. Só o `/atualizar` e o `/voltar-versao` mudam esse número (seção 4).

### 9.2 Conferência de início de sessão
Rápida e leve, antes do curso ativo, em toda sessão: confere a presença dos arquivos sem abri-los, e só lê esta seção 9.2 deste documento. **Com terminal,** `python3 ferramentas/escola.py conferir` faz os itens 1 a 3 numa tela (versão, verificador, espelho, mapa do módulo, revisões vencidas e avaliações abertas); o Mestre só completa o que o script não vê, como as instruções coladas e um rascunho pendente no projeto.
1. **Arquivos:** confere no projeto os oito arquivos de `motor/`, os três de `escola/` e, do curso ativo, `curso/instrucoes.md`, `curso/grade.md`, `curso/praticas.md`, `registro/progresso.md` e, se o módulo atual já começou, o arquivo dele (módulo que ainda não começou não tem arquivo: o roteiro nasce na primeira aula). Faltando algum: para antes da aula, lista o que falta e ensina a restaurar (espelhar de novo a partir de `projeto/` no repositório, seção 9.6). Nunca improvisa um documento ausente.
2. **Instruções:** confere se as instruções fixas são o roteador (começam com "# Escola do Mestre Pai Mei") e se a versão do motor que elas citam bate com a da escola (cabeçalho de `escola/instrucoes.md`, seção 9.1).
   - **Vazias ou outro texto:** para. Nenhuma aula, prova ou revisão até colarem o roteador; o Mestre entrega o arquivo pronto para colar. Se o conhecimento mostra uma escola que já tem cursos e o projeto não tem o roteador, o aviso inclui: "este projeto pode ser um segundo projeto sobre a mesma escola" (seção 2).
   - **Versão diferente:** avisa e indica o `/verificar`.
   - **Texto de partida numa escola que já tem curso:** para e entrega o roteador.
   - **Verificador:** se a sessão tem o repositório, olha o resultado do último CI do ramo principal (seção 9.7). Vermelho: avisa numa linha e corrige antes de gravar qualquer coisa nova. A aula segue; o verificador nunca trava a aula, só a gravação.
   - **Cópia de versão:** se o painel, as regras do curso ativo ou o `CLAUDE.md` da escola citam um número de versão do motor ou do roteador (documento anterior à v0.2.29), o Mestre não usa esse número: a versão é a da fonte (seção 9.1). No painel, que é registro do Mestre, tira o número na hora; nas regras e no `CLAUDE.md`, deixa a limpeza para o próximo `/atualizar` e avisa numa linha se o número diverge da fonte.
3. **Espelho:** se a sessão tem o repositório da escola ligado (ou consegue ligá-lo), confere a base e um rascunho pendente (seção 9.6). Sem o repositório, segue só com o projeto e grava o rascunho no fim.
4. **Versão nova:** no máximo uma vez por semana (a data da última consulta fica no painel, na linha "Template consultado em", só com a data), se conseguir ler o `CHANGELOG.md` do template, compara a primeira linha dele com a versão da escola (seção 9.1). Havendo versão nova, só **avisa numa linha**, com a compatibilidade, e pergunta se o discípulo quer atualizar agora, no fim do módulo ou depois. Não insiste: o aviso volta no máximo uma vez por semana. Sem acesso à web, pula este item em silêncio.

Tudo certo, a conferência não gera mensagem: a sessão segue.

### 9.3 Atualizar (`/atualizar`)
1. **Ponto de restauração:** commit e push da escola como está, com o hash anotado no changelog do curso como `escola-antes-<versão nova>`. Se a sessão puder criar tags, cria também a tag de mesmo nome.
2. **Plano:** num clone do template, `python3 <template>/ferramentas/escola.py --escola <escola> atualizar --template <template>` lista o que troca, o que é novo, o que sai e os cursos a migrar. O Mestre lê as linhas do `CHANGELOG.md` entre a versão da escola e a nova e resume a compatibilidade. No meio de um módulo, só aplica versão de compatibilidade **total**; migração ou quebra espera o fim do módulo, salvo pedido expresso do discípulo.
3. **Aplicar num ramo** (`atualizacao/<versão>`): o mesmo comando com `--aplicar` copia o motor, as ferramentas (`ferramentas/`, `.githooks/`, `.github/workflows/verificar.yml`, `.claude/`), o `criar-curso.md` e o `cartucho/`, troca a versão no cabeçalho de `escola/instrucoes.md`, roda as migrações (a da v0.3.0 converte os registros em Markdown para `estado/`, com prova de que o Markdown gerado sai idêntico) e marca a base `pendente-projeto`. Campo novo de registro é preenchido aqui, nunca depois.
4. **Prova de compatibilidade:** o verificador e os testes passam no ramo (seção 9.7); o painel, o mapa do módulo e o nível continuam legíveis; nenhuma revisão, lacuna ou nota se perdeu (diferença lado a lado com o ponto de restauração).
5. **"Sim" do discípulo**, só depois da prova: merge (anotado como `escola-<versão>`), espelho no projeto (seção 9.6), linha no changelog do curso e, se o roteador mudou, o arquivo pronto para colar (seção 6, passo 9).
6. Falhou alguma coisa no caminho: descarta o ramo; a escola fica como estava.

### 9.4 Voltar de versão (`/voltar-versao`)
1. O Mestre lista os pontos de restauração (`escola-…` no changelog do curso, com o hash, ou nas tags) e diz o que voltaria.
2. Volta as NORMAS (motor, regras, grade, práticas, roteador) para a tag escolhida.
3. **Preserva o que o discípulo fez depois:** progresso, módulos, nível e avaliações ficam como estão. Se um registro usa um campo que a versão antiga não conhece, o campo fica e ganha a nota "da versão <x>, sem uso".
4. Grava a volta como mudança nova (commit anotado como `escola-volta-<versão>`), nunca reescrevendo o histórico. O template não é tocado: a última versão do motor continua lá para quando o discípulo quiser tentar de novo.
5. Atualiza o projeto e, se o roteador mudou, entrega o arquivo pronto para colar.

### 9.5 Sem acesso de escrita
Plano Free ou sessão sem repositório: a conferência e o aviso funcionam; atualizar e voltar viram passo a passo guiado, com o Mestre dizendo cada arquivo a trocar e conferindo no fim ([capacidades.md](capacidades.md)). Sem ponto de restauração confirmado, o Mestre não atualiza.

### 9.6 Espelho do projeto (repositório → projeto)
O repositório é a fonte; o projeto da IA, espelho de mão única. Vale onde a conversa do projeto consegue ligar o repositório da escola (na Claude, conversas do projeto no app, na web ou numa sessão do Claude Code ligada ao projeto). Nas outras IAs, o discípulo atualiza o conhecimento do projeto a partir do repositório.

**Base:** `historico/sincronia.md`, só no repositório, guarda a data, o commit, o estado (`sincronizada` ou `pendente-projeto`) e o SHA-256 de cada documento de `projeto/` como foi levado ao projeto. Ninguém edita à mão.

**Depois de cada push que muda `projeto/`:** o Mestre leva ao projeto os documentos cujo hash difere da base, confere o hash devolvido e grava a base `sincronizada`. Se não der para espelhar agora, a base fica `pendente-projeto`, e a próxima conversa no projeto faz isso no início.

**Sessão sem terminal** (sem rodar o `escola.py`): o Mestre ensina normalmente, mas não altera documento nenhum do projeto. No fim, grava no projeto `cursos/<slug>/registro/rascunho.md`, com a entrada do `registrar` num bloco `json`. A próxima sessão com terminal lê o rascunho, roda `escola.py registrar`, espelha e apaga o rascunho. A conferência de início sempre procura um rascunho pendente.

**Na CLI do discípulo** (Claude Code no computador, com a escola clonada), sem acesso ao projeto: grava pelo `escola.py`, faz commit e push, e deixa a base `pendente-projeto`. A próxima conversa no projeto espelha.

**Proteções:** `estado/`, `avaliacoes/` e `historico/` vivem só no repositório; sem base, o Mestre não sobrescreve nada no projeto sem antes comparar e mostrar a diferença; repositório inacessível não trava a aula (vale o rascunho); segredos nunca entram ([seguranca.md](seguranca.md)).

### 9.7 Ferramentas e verificador (regras garantidas por código)
O que é mecânico não depende da memória do Mestre. O Mestre decide; o script grava e confere. Tudo só com a biblioteca padrão do Python.

| Comando (`ferramentas/escola.py`) | Faz |
|---|---|
| `conferir` | a conferência de início (seção 9.2) numa tela |
| `registrar --entrada <json>` | grava o REGISTRO da sessão: roteiro, "parou em", sessão, painel, nível, agenda; recusa entrada fora do schema e Palavra do Mestre repetida |
| `gerar` | gera painel, nível e módulos a partir do estado |
| `iniciar` | cria o estado de um curso novo ([criar-curso.md](../criar-curso.md)) |
| `revisao agendar · vencidas · concluir` | agenda D+1, D+7 e D+30 e marca o resultado ([metodo.md](metodo.md), seção 6) |
| `avaliacao abrir · revelar` | nonce, hash registrado no estado antes da primeira pergunta, revelação conferida ([metodo.md](metodo.md), seção 2) |
| `migrar` | converte registros em Markdown (motor anterior à v0.3.0) para o estado, com prova de identidade |
| `atualizar` | aplica uma versão nova do motor (seção 9.3) |

Os schemas do estado e da entrada do `registrar` ficam em `ferramentas/schemas/`. Nas sessões do Claude Code, cada comando tem uma skill em `.claude/skills/`, que o agente carrega quando precisa.

**Verificador:** `ferramentas/verificar.py` confere o repositório e diz "tudo certo" ou lista as falhas.

| Checagem | O que barra |
|---|---|
| `estrutura` | arquivo do motor, da escola ou do curso ausente; roteador sem "Motor vX.Y.Z" no cabeçalho |
| `versao-copiada` | número de versão do motor ou do roteador fora da fonte única (seção 4) |
| `estado` | estado do curso fora dos schemas de `ferramentas/schemas/` (campo faltando, formato errado, mais de 3 REGISTROs, linha obrigatória do painel ausente); curso sem `estado/` |
| `gerado` | painel, nível ou módulo diferente do que o estado gera: edição à mão ou `escola.py gerar` esquecido |
| `sincronia` | base `sincronizada` com hash que não bate, ou documento que a base não conhece |
| `segredo` | token, chave ou `ANTHROPIC_API_KEY` com valor em qualquer arquivo |
| `avaliacao` | gabarito sem respostas ou correção, hash que não bate, gabarito ou respostas reescritos |
| `changelog`, `cabecalho`, `compatibilidade`, `semver` | no template: versão fora de ordem, arquivo do motor mudado sem cabeçalho novo, versão "total" que mexe em modelo de registro, migração que só sobe o último número |

**Onde roda:**
- **CI** (`.github/workflows/verificar.yml`): em todo push e PR, no GitHub Actions, com os testes de `ferramentas/testes/`. Falhou, o commit fica vermelho e o dono recebe e-mail.
- **Hook de pre-push** (`.githooks/pre-push`): antes de cada push, no clone. Liga-se uma vez por clone com `python3 ferramentas/verificar.py --instalar`.
- **Hook do Claude Code** (`.claude/settings.json` → `ferramentas/hook_claude.py`): antes de um `git push` do agente, roda o verificador; bloqueia `ANTHROPIC_API_KEY` e `claude --bare`; na escola, bloqueia edição à mão em `motor/` e nos registros gerados.

**Bloqueio no servidor:** onde o plano do GitHub permite proteção de ramo (repositório público, ou privado com plano pago), o ramo principal exige PR e o CI verde, **sem exceção para administradores**: o Mestre age com as credenciais do discípulo, e uma proteção que o administrador atravessa não prende o Mestre. Sem proteção de ramo, valem os hooks e o aviso do CI, e a conferência 9.2 olha o status.

**Limites:** o verificador nunca trava a aula, só a gravação. Sessão sem terminal ensina e grava só o rascunho (seção 9.6); o script e o verificador rodam na próxima sessão com terminal. Exceção a uma checagem só com o "sim" do discípulo, numa linha de `.verificar-excecoes` (`<checagem> <caminho> | <motivo> | <data>`), que o próprio verificador mostra em toda execução. Regra nova que pode ser conferida por código entra no verificador na mesma versão que entra no texto.

