# Versionamento e mudanças

> **Status: NORMA.** Motor v0.2.8, 08/12/2026. Ler em toda sessão /sugestoes e antes de qualquer mudança no motor, na escola ou num curso.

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

A escola é um projeto na IA com vários cursos, e um repositório privado que guarda a foto do projeto. O repositório da escola se chama sempre `templo-de-treinamento-lotus-branco`: o nome é padrão, e os cursos novos entram nele.

```text
motor/                  cópia do motor do template (não editar)
escola/
  instrucoes.md         cópia oficial do roteador (o texto das instruções fixas do projeto)
  discipulo.md          perfil do discípulo, compartilhado por todos os cursos
  cursos.md             índice dos cursos: slug, nome, status, perfil, módulo atual
cursos/<slug>/
  curso/                regras do curso (instrucoes.md), grade, práticas, biblioteca, critérios de nível
  registro/             painel, módulos, nível, sugestões e os registros próprios do curso
  historico/            changelog do curso
```

No repositório da escola: `projeto/` (foto, com os mesmos caminhos), `projeto/instrucoes-coladas.md`, `avaliacoes/<slug>/…` e o arquivo de regras do agente de terminal na raiz. Repositórios de laboratório de cada curso ficam à parte, também privados.

**Motor congelado (escolas criadas a partir da v0.2.8):** o repositório da escola nasce do template com **Use this template**, privado. Na raiz ficam a cópia do template na versão do dia (`motor/`, `cartucho/`, `criar-curso.md`, `escola/` com os modelos, `adaptadores/`, `CHANGELOG.md`). Essa cópia é NORMA: ninguém edita, e a versão dela é a última linha do `CHANGELOG.md` da raiz. O conhecimento do projeto lê esse repositório, e não o template público.
- Os arquivos da raiz em `escola/` e `cartucho/` são **modelos** (têm `{{...}}`). Os documentos reais da escola e dos cursos são os do projeto; a foto deles fica em `projeto/`.
- Mesmo caminho em dois lugares: o documento do projeto vence o modelo da raiz, e a foto em `projeto/` nunca é fonte.
- **Atualizar o motor** é decisão do discípulo, no `/sugestoes`, entre módulos (nunca no meio de um): o Mestre mostra o que mudou no `CHANGELOG.md` do template, e, com o "sim", traz os arquivos novos para a raiz num commit `Versao: motor-vX` e pede para sincronizar o conhecimento do projeto. Sem acesso de escrita ao repositório, o Mestre ensina o discípulo a fazer isso.
- Escolas anteriores à v0.2.8 guardam a cópia do motor em `projeto/motor/` e continuam valendo assim.

## 3. Fonte da verdade

| Parte | Fonte da verdade | Cópias |
|---|---|---|
| **Motor** | O repositório do template | A escola guarda uma cópia de `motor/`, com a versão no cabeçalho. Ninguém edita a cópia; muda-se no template e atualiza-se a cópia |
| **Escola e cursos** (roteador, perfil, regras, cartucho e registros) | O projeto da IA, onde o Mestre lê e escreve | Foto de mão única no repositório privado da escola |

## 4. Versões

| Artefato | Onde está a versão |
|---|---|
| Motor | `CHANGELOG.md` do template; a escola declara a versão no cabeçalho do roteador |
| Roteador da escola | Cabeçalho de `escola/instrucoes.md` |
| Regras do curso | Cabeçalho de `cursos/<slug>/curso/instrucoes.md` |
| Grade do curso | Cabeçalho de `cursos/<slug>/curso/grade.md` |

- **MAJOR:** muda regra, gate, estrutura ou nível.
- **MINOR:** acrescenta conteúdo ou corrige uma contradição sem mudar mínimos de gate ou de nível.
- **PATCH:** corrige texto ou link.

## 5. Matriz de impacto: se mudar X, revisar Y

| Se mudar… | Revisar também |
|---|---|
| Qualquer documento do projeto | foto no repositório antes e depois (seção 8) |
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
5. Fazer a foto antes de editar (seção 8).
6. Aplicar seguindo a matriz da seção 5. Se a mudança for genérica, ela vai para o motor, no template, e a escola atualiza a sua cópia.
7. Subir a versão do artefato.
8. Registrar: uma linha no changelog do curso e o detalhe na mensagem do commit da foto final.
9. Se mudou o roteador:
   - **o Mestre entrega no chat um arquivo pronto para colar** (`instrucoes-do-projeto.txt`), com o texto já sem as linhas de cabeçalho, e diz exatamente onde colar, pelo adaptador da IA ([adaptadores/claude.md](../adaptadores/claude.md), seção "Colar as instruções");
   - opcional: o discípulo copia direto de `escola/instrucoes.md`, a partir do título, sem as duas linhas de cabeçalho;
   - o discípulo apaga o texto antigo inteiro e cola o novo;
   - na conversa seguinte, o Mestre confere primeiro se colaram o documento certo (o roteador começa com "# Escola do Mestre Pai Mei"; as regras de um curso nunca vão para as instruções fixas), depois valida seção a seção contra a cópia oficial e registra a validação na mensagem do commit.
10. Fechar o item nas sugestões (aplicada, recusada ou adiada, com motivo).

## 7. Sessão /sugestoes

- É manutenção, não estudo: não gera REGISTRO de progresso e não cobra revisões, só lembra as vencidas.
- Uma conversa aberta como /sugestoes continua sendo de melhorias até o discípulo pedir estudo.
- **Mudança de NORMA só em sessão com acesso ao repositório.** Sem acesso, a ideia é discutida e registrada como aberta, e aplicada depois.

## 8. Foto no repositório da escola

- **Onde:** no repositório privado da escola, pasta `projeto/`, com os mesmos caminhos dos documentos do projeto, mais o texto colado nas instruções fixas (`projeto/instrucoes-coladas.md`). Ninguém edita `projeto/` à mão; só o Mestre commita lá.
- **Foto antes de editar** (toda sessão com acesso ao repositório):
  1. Ler todos os documentos do projeto e as instruções coladas.
  2. Comparar com `projeto/` no repositório remoto.
  3. Se houver diferença: commitar a captura e fazer o push **antes** de qualquer edição, e confirmar que o commit remoto é o mesmo do local. Se a diferença não foi feita pelo Mestre, avisar e perguntar antes de seguir.
  4. Só então editar.
  5. No fim, nova foto: commit com mensagem no formato do modelo, push, confirmação do commit remoto e relato do hash no chat.
- **Conferência por hash:** se a ferramenta do projeto devolver o hash do conteúdo gravado, compare com o hash do arquivo da foto. É a prova mais barata de que as duas cópias são iguais.
- **Sessão sem acesso ao repositório:** só edita REGISTRO; NORMA não muda. A próxima sessão com acesso captura tudo.
- **Marca de versão:** o commit que fecha uma versão traz na mensagem a linha `Versao: <artefato>-vX`, com o slug do curso quando o artefato é de um curso (por exemplo, `Versao: llms-grade-v2.1`).
- **Avaliações** (`avaliacoes/<slug>/`) não são foto: são registro nativo do repositório, gravado só depois da revelação, e não se reescrevem (o que vier depois vai para `correcao.md`).
- **Recuperação:** qualquer documento volta a qualquer commit. O Mestre lê do repositório, mostra a diferença ao discípulo e regrava no projeto com o aval dele.
- **Segredos:** nunca entram na foto, nem em avaliação, nem em commit ([seguranca.md](seguranca.md)).
