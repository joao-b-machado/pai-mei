---
name: sugestoes
description: Aplica uma mudança aprovada na escola do Mestre Pai Mei (regras ou grade de um curso, roteador, perfil, ou o motor no template). Use numa sessão /sugestoes, depois do "sim" do discípulo, com acesso ao repositório.
---

# Aplicar uma mudança (/sugestoes)

As regras ficam em `motor/versionamento.md`, seções 4 e 5: nada muda sem o "sim" do discípulo; NORMA só muda com acesso ao repositório; ideia nova entra como aberta. Esta skill é o como.

## Matriz de impacto: se mudar X, revisar Y

| Se mudar… | Revisar também |
|---|---|
| Qualquer documento da escola | gravação no repositório e espelho no projeto (`motor/versionamento.md`, seções 7 e 8.6) |
| Motor | CHANGELOG do template; na escola, cópia de `motor/`, cabeçalho do roteador e as sugestões do curso onde a ideia nasceu |
| Skill do Mestre | a fonte fica em `.agents/skills/`; `.claude/skills/` é cópia: `python3 ferramentas/verificar.py --corrigir-skills` |
| Regras do repositório | `AGENTS.md` (a fonte); o `CLAUDE.md` só importa e acrescenta o que é do Claude |
| Roteador da escola | cópia oficial `escola/instrucoes.md`, validação do texto colado, changelog dos cursos afetados |
| Perfil do discípulo | `escola/discipulo.md`; o perfil por curso nas regras de cada curso |
| Regras de um curso | `cursos/<slug>/curso/instrucoes.md`, mapa de documentos do curso, changelog do curso |
| Grade: módulo, roteiro, leitura ou prática | biblioteca, práticas, critérios de nível, arquivo do módulo em andamento, painel, changelog |
| Duração ou ordem dos módulos | mapa da grade, previsões de nível, agenda do painel |
| Critério de nível | critérios de nível, registro de nível, changelog |
| Avaliação (pré-registro, rubrica) | metodo, modelos e as regras do repositório da escola |
| Curso novo, renomeado ou encerrado | `escola/cursos.md`, mapa de documentos do roteador |
| Documento novo, renomeado ou apagado | mapa de documentos, links no painel e nos módulos, comandos |

## Passo a passo de uma mudança

1. Registrar a ideia nas sugestões do curso ativo como **aberta**. Ideia da escola ou do motor vai para as sugestões do curso em que nasceu, marcada "escola" ou "template".
2. Checar se já existe: motor, grade, práticas, sugestões recusadas. Se existir, dizer onde.
3. Discutir: o Mestre argumenta, inclusive contra, e explica o custo.
4. O discípulo decide. Sem aprovação, nada muda.
5. Conferir que o repositório e o espelho estão em dia antes de editar (motor/versionamento.md, seção 8.6).
6. Aplicar seguindo a matriz acima. Se a mudança for genérica, ela vai para o motor, no template, e a escola atualiza a sua cópia.
7. Subir a versão do artefato.
8. Registrar: uma linha no changelog do curso e o detalhe na mensagem do commit.
9. Se mudou o roteador:
   - **o Mestre entrega no chat um arquivo pronto para colar** (`instrucoes-do-projeto.txt`), com o texto já sem as linhas de cabeçalho, e diz exatamente onde colar, pelo adaptador da IA ([adaptadores/claude.md](../../../adaptadores/claude.md), seção "Colar as instruções"; noutra IA, [adaptadores/outras-ias.md](../../../adaptadores/outras-ias.md));
   - opcional: o discípulo copia direto de `escola/instrucoes.md`, a partir do título, sem as duas linhas de cabeçalho;
   - o discípulo apaga o texto antigo inteiro e cola o novo;
   - na conversa seguinte, o Mestre confere primeiro se colaram o documento certo (o roteador começa com "# Escola do Mestre Pai Mei"; as regras de um curso nunca vão para as instruções fixas), depois valida seção a seção contra a cópia oficial e registra a validação na mensagem do commit.
10. Fechar o item nas sugestões (aplicada, recusada ou adiada, com motivo) e movê-lo para `historico/<slug>/sugestoes-fechadas.md`, no repositório. No projeto ficam só as abertas.

## Formatos

### Linha do changelog do curso (no repositório: `historico/<slug>/mudancas.md`)

```text
| <dd/mm/aaaa> | <artefato e versão: motor vX, roteador vY, regras vZ, grade vW> | <a mudança em uma linha> | <commit: hash, ou a linha "Versao: ..." do commit que fecha a versão> |
```

### Mensagem do commit

```text
<Registro|Foto do projeto|Mudança>: <resumo em uma linha>

O quê: <mudanças>
Por quê: <motivo, quem pediu, número da sugestão>
Documentos tocados: <lista>
Validação: <quando aplicável: instruções coladas conferidas seção a seção>

Versao: <artefato-vX, com o slug do curso quando for de um curso; só no commit que fecha uma versão>
```

### Item de sugestão (abertas: `cursos/<slug>/registro/sugestoes.md`; fechadas: `historico/<slug>/sugestoes-fechadas.md`, no repositório)

```text
| <nº> | <data> | <ideia> | <aberta | aplicada | recusada | adiada> | <motivo ou versão em que entrou; "escola" ou "template" quando não for só do curso> |
```
