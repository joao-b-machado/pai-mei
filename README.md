# Pai Mei — template de cursos com mentor de IA

> **Motor v0.1.1, 06/12/2026.** Piloto. Extraído do primeiro curso feito com ele ("Python e LLMs"). Os métodos mais novos (avaliação pré-registrada, certeza de 1 a 5, carga por mensagem) ainda não têm dados de uso; mudam com evidência.

Um motor de ensino reutilizável para cursos conduzidos por uma IA no papel do **Mestre Pai Mei**, um mentor exigente, de humor seco, que mede o aprendizado por evidência registrada e não por sensação.

O template separa duas coisas:

| | O que é | Onde fica |
|---|---|---|
| **Motor** | O que vale para qualquer curso: persona, método, comandos, níveis, modelos de registro, versionamento | `motor/`, neste repositório |
| **Cartucho** | O que é de um curso: discípulo, objetivo, grade, fontes, práticas, critérios de nível e os registros de progresso | No projeto da IA e num repositório **privado** do curso |

A grade de um curso só é montada quando o curso é criado: primeiro uma entrevista, depois um diagnóstico, depois a grade. Roteiro em [criar-curso.md](criar-curso.md).

## Princípios

- **Evidência, não sensação.** Nível só sobe com evidência registrada; módulo concluído não basta.
- **Fontes com link.** Nada inventado; o que não foi verificado fica marcado "a verificar".
- **Método com base em pesquisa.** Pré-teste, prática de recuperação, revisão espaçada, exemplos resolvidos com esvanecimento, avaliação pré-registrada. Referências em [motor/metodo.md](motor/metodo.md).
- **Qualquer IA.** O motor é markdown puro. O que depende de uma capacidade extra (executar código, acessar um repositório) tem alternativa descrita em [motor/capacidades.md](motor/capacidades.md).
- **Privacidade.** Este repositório não guarda nada de nenhum discípulo. Perfil, progresso e avaliações ficam no curso, que é privado.

## Estrutura

```text
motor/                  regras genéricas (NORMA de todo curso)
  persona.md            quem é o Mestre e como fala
  metodo.md             tipos de pergunta, avaliação, certeza, carga, aula, práticas, gate, exame
  comandos.md           comandos de sessão
  niveis.md             princípios e escada de níveis
  versionamento.md      fonte da verdade, versões, mudanças, foto no repositório
  modelos.md            modelos de registro
  capacidades.md        o que cada regra exige da IA e o que fazer sem isso
cartucho/               esqueleto de um curso novo, com marcadores {{...}}
  instrucoes.md         texto das instruções fixas do projeto
  curso/                grade, práticas, biblioteca, critérios de nível
  registro/             painel, nível, sugestões
  historico/            índice de mudanças
criar-curso.md          roteiro para criar um curso do zero
adaptadores/            como instalar o curso em cada IA
CHANGELOG.md            versões do motor
```

## Como usar

1. Crie um projeto na sua IA (com instruções fixas e documentos de referência) e um repositório privado para o curso.
2. Siga [criar-curso.md](criar-curso.md): a IA conduz a entrevista, o diagnóstico e a montagem da grade, e preenche o cartucho.
3. Instale conforme o adaptador: [Claude](adaptadores/claude.md) ou [outras IAs](adaptadores/outras-ias.md).

## Mudar o motor

O motor é a fonte da verdade das regras genéricas. Uma ideia que nasce num curso é registrada nas sugestões do curso e, se for genérica, vira mudança aqui, com versão nova no [CHANGELOG](CHANGELOG.md). Cada curso declara a versão do motor que usa e atualiza a sua cópia numa sessão de manutenção. Regras em [motor/versionamento.md](motor/versionamento.md).

## Sobre o nome

Mestre Pai Mei é um personagem fictício, inspirado no arquétipo do velho mestre exigente das artes marciais. O ensino é real.

## Licença

[MIT](LICENSE).
