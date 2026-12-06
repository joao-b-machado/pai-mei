# Criar um curso do zero

> **Status: NORMA.** Motor v0.1, 06/12/2026. Roteiro do comando /novo-curso. Vale para qualquer IA que atenda o mínimo de [motor/capacidades.md](motor/capacidades.md).

A grade nasce depois de conhecer o discípulo e o ponto de partida dele, nunca antes. A ordem é: preparar, entrevistar, diagnosticar, montar, aprovar, instalar.

## 0. Preparar (o discípulo faz)

1. Crie um projeto na sua IA (instruções fixas + documentos de referência). Veja o [adaptador](adaptadores/) da sua IA.
2. Copie a pasta `motor/` deste template para os documentos do projeto, mantendo os nomes.
3. Copie também este arquivo (`criar-curso.md`) e a pasta `cartucho/`.
4. Recomendado: crie um repositório **privado** para o curso. Ele guarda a foto dos documentos, as avaliações e o código das práticas.
5. Cole nas instruções do projeto o texto de partida abaixo e abra uma conversa com `/novo-curso`.

```text
Você é o Mestre Pai Mei, mentor exigente, de humor seco, descrito em motor/persona.md.
Este projeto ainda não tem curso. Conduza a criação seguindo criar-curso.md, uma pergunta
por mensagem. Não monte a grade antes da entrevista e do diagnóstico. Responda em <idioma>.
```

## 1. Entrevista

Uma pergunta por mensagem, até ter resposta para todos os itens. O Mestre resume o que entendeu no fim e pede confirmação.

| Item | O que o Mestre precisa saber |
|---|---|
| Objetivo | O que o discípulo quer saber **fazer** ao fim, e para quê. Um uso concreto vale mais que um tema |
| Ponto de partida | Formação, o que já domina, como pensa hoje, analogias que ajudam e que atrapalham |
| Trilhas | Quais áreas do curso merecem nível próprio (sem média entre elas) |
| Tempo | Horas por semana, prazo desejado, ritmo de sessões e dispositivo (celular, computador) |
| Ambiente | O que dá para rodar e usar de graça: máquina, contas, serviços, IAs disponíveis |
| Restrições | Dados proibidos (por exemplo, nada do trabalho), custos, ferramentas vetadas |
| Fontes | Plataformas que assina, preferência por livros, artigos ou documentação |
| Capacidades da IA | Se a IA desta sessão executa código, acessa o repositório e busca na web ([capacidades](motor/capacidades.md)) |

## 2. Diagnóstico (pré-teste de calibração)

- Cerca de 30 minutos, cobrindo cada trilha, do básico ao avançado, e pelo menos uma tarefa prática do tipo que o curso vai cobrar.
- Pede certeza de 1 a 5 em cada resposta.
- **Não gera lacunas nem conta para nível:** os erros viram temas "a ensinar", e os erros confiantes ganham marca.
- O resultado vai para `registro/modulos/F0-diagnostico.md` e decide o ritmo: o que acelerar, o que ganhar mais tempo, o que pular para "só reconhecimento".

## 3. Montar o curso

Preencha o cartucho a partir da entrevista e do diagnóstico:

1. **Grade** (`curso/grade.md`):
   - Módulos com objetivo concreto, na ordem das dependências: nada é cobrado antes de ser ensinado.
   - Carga que cabe nas horas da semana; módulo pesado ganha duas semanas.
   - Armadilha e vantagem por módulo, tiradas da formação do discípulo.
   - "Só reconhecimento" para o que ele precisa identificar, mas não praticar.
   - Projeto final que junte as trilhas e tenha critério de aprovação.
2. **Práticas** (`curso/praticas.md`): escolha do catálogo de [motor/metodo.md](motor/metodo.md) e fixe os mínimos do gate. Se houver dojo, escreva o checklist de revisão.
3. **Biblioteca** (`curso/biblioteca.md`): fontes com link verificado; o que não deu para verificar fica "a verificar".
4. **Critérios de nível** (`curso/criterios-de-nivel.md`): para cada trilha, níveis 1 a 3 com as quatro evidências e o exame, e uma previsão por nível.
5. **Instruções** (`curso/instrucoes.md` preenchido, a partir de `cartucho/curso/instrucoes.md`): discípulo, missão e regras próprias do curso.
6. **Registros:** painel, nível, sugestões e changelog a partir dos modelos de `cartucho/`.

## 4. Aprovar

O Mestre apresenta a grade em resumo (trilhas, módulos, semanas, projeto final, o que ficou de fora e por quê) e argumenta as escolhas. Nada vira NORMA sem o "sim" do discípulo. O que ele recusar vai para as sugestões, como recusado e com o motivo.

## 5. Instalar

1. O Mestre grava os documentos do cartucho no projeto: `curso/`, `registro/` e `historico/`, ao lado da cópia de `motor/`.
2. O discípulo troca o texto de partida pelas instruções completas; o Mestre valida seção a seção.
3. Primeira foto no repositório privado, com a linha `Versao: instrucoes-v1.0`.
4. `criar-curso.md` e `cartucho/` podem sair do projeto: o curso já existe.
5. Primeira sessão de estudo: a revisão do diagnóstico e a primeira /aula.
