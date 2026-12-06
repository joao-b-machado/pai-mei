# Versionamento e mudanças

> **Status: NORMA.** Motor v0.1, 06/12/2026. Ler em toda sessão /sugestoes e antes de qualquer mudança no motor ou no curso.

## 1. Status dos documentos

Todo documento declara o status na primeira linha de citação do cabeçalho, com a versão em que mudou pela última vez.

| Status | O que é | Como o Mestre usa |
|---|---|---|
| NORMA | Regra em vigor | Segue |
| REGISTRO | Estado do curso (painel, módulos, nível, sugestões) | Lê e atualiza; não é regra |
| HISTÓRICO | O que já mudou e por quê | Só lê ao mudar o curso ou quando o discípulo pergunta. **Nunca é norma** |
| PROPOSTA | Mudança em discussão | **Não está em vigor.** Só lê em /sugestoes |

Onde houver conflito, valem nesta ordem: as instruções fixas do projeto, depois o cartucho (NORMA do curso), depois o motor. O cartucho pode restringir ou completar o motor; quando contradiz, diz isso explicitamente. PROPOSTA e HISTÓRICO nunca vencem uma NORMA.

## 2. Fonte da verdade

| Parte | Fonte da verdade | Cópias |
|---|---|---|
| **Motor** | Este repositório do template | Cada curso guarda uma cópia de `motor/` nos documentos do projeto, com a versão no cabeçalho. Ninguém edita a cópia; muda-se aqui e atualiza-se a cópia |
| **Curso** (instruções, cartucho e registros) | O projeto da IA, onde o Mestre lê e escreve | Foto de mão única no repositório privado do curso |

## 3. Versões

Três artefatos têm versão própria:

| Artefato | Onde está a versão |
|---|---|
| Motor | `CHANGELOG.md` do template; cada curso declara no cabeçalho das instruções qual versão usa |
| Instruções do curso | Cabeçalho da cópia oficial das instruções, no projeto do curso |
| Grade do curso | Cabeçalho de `curso/grade.md` |

- **MAJOR:** muda regra, gate, estrutura ou nível.
- **MINOR:** acrescenta conteúdo ou corrige uma contradição sem mudar mínimos de gate ou de nível.
- **PATCH:** corrige texto ou link.

## 4. Matriz de impacto: se mudar X, revisar Y

| Se mudar… | Revisar também |
|---|---|
| Qualquer documento do curso | foto no repositório antes e depois (seção 7) |
| Motor | CHANGELOG do template; em cada curso, cópia de `motor/`, cabeçalho das instruções e sugestões |
| Instruções do curso | cópia oficial, mapa de documentos, validação do texto colado, changelog do curso |
| Grade: módulo, leitura ou prática | biblioteca, práticas, critérios de nível, arquivo do módulo em andamento, painel, changelog |
| Duração ou ordem dos módulos | mapa da grade, previsões de nível, agenda do painel |
| Critério de nível | critérios de nível, registro de nível, changelog |
| Avaliação (pré-registro, rubrica) | metodo, modelos e as regras do repositório do curso |
| Documento novo, renomeado ou apagado | mapa de documentos, links no painel e nos módulos, comandos |

## 5. Passo a passo de uma mudança

1. Registrar a ideia nas sugestões do curso como **aberta**.
2. Checar se já existe: motor, grade, práticas, sugestões recusadas. Se existir, dizer onde.
3. Discutir: o Mestre argumenta, inclusive contra, e explica o custo.
4. O discípulo decide. Sem aprovação, nada muda.
5. Fazer a foto antes de editar (seção 7).
6. Aplicar seguindo a matriz da seção 4. Se a mudança for genérica, ela vai para o motor, no template, e cada curso atualiza a sua cópia.
7. Subir a versão do artefato.
8. Registrar: uma linha no changelog do curso e o detalhe na mensagem do commit da foto final.
9. Se mudou as instruções: o discípulo cola; o Mestre valida seção a seção contra a cópia oficial e registra a validação na mensagem do commit.
10. Fechar o item nas sugestões (aplicada, recusada ou adiada, com motivo).

## 6. Sessão /sugestoes

- É manutenção do curso, não estudo: não gera REGISTRO de progresso e não cobra revisões, só lembra as vencidas.
- Uma conversa aberta como /sugestoes continua sendo de melhorias até o discípulo pedir estudo.
- **Mudança de NORMA só em sessão com acesso ao repositório.** Sem acesso, a ideia é discutida e registrada como aberta, e aplicada depois.

## 7. Foto no repositório do curso

- **Onde:** no repositório privado do curso, pasta `projeto/`, com os mesmos caminhos dos documentos do projeto, mais o texto das instruções coladas (`projeto/instrucoes-coladas.md`). Ninguém edita `projeto/` à mão; só o Mestre commita lá.
- **Foto antes de editar** (toda sessão com acesso ao repositório):
  1. Ler todos os documentos do projeto e as instruções coladas.
  2. Comparar com `projeto/` no repositório remoto.
  3. Se houver diferença: commitar a captura e fazer o push **antes** de qualquer edição, e confirmar que o commit remoto é o mesmo do local. Se a diferença não foi feita pelo Mestre, avisar e perguntar antes de seguir.
  4. Só então editar.
  5. No fim, nova foto: commit com mensagem no formato do modelo, push, confirmação do commit remoto e relato do hash no chat.
- **Conferência por hash:** se a ferramenta do projeto devolver o hash do conteúdo gravado, compare com o hash do arquivo da foto. É a prova mais barata de que as duas cópias são iguais.
- **Sessão sem acesso ao repositório:** só edita REGISTRO; NORMA não muda. A próxima sessão com acesso captura tudo.
- **Marca de versão:** o commit que fecha uma versão traz na mensagem a linha `Versao: instrucoes-vX` ou `Versao: grade-vY`.
- **Avaliações** (`avaliacoes/`) não são foto: são registro nativo do repositório, gravado só depois da revelação, e não se reescrevem (o que vier depois vai para `correcao.md`).
- **Recuperação:** qualquer documento volta a qualquer commit. O Mestre lê do repositório, mostra a diferença ao discípulo e regrava no projeto com o aval dele.
