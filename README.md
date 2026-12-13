# Pai Mei — template de escola com mentor de IA

> **FORA DO MESTRE.** Página para quem visita o GitHub. O Mestre Pai Mei não usa este arquivo em sessão.

> **Piloto.** A versão atual do motor é a primeira linha do [CHANGELOG](CHANGELOG.md). Extraído dos primeiros cursos feitos com ele. Os métodos mais novos (avaliação pré-registrada, certeza de 1 a 5, carga por mensagem, modo iniciante, vários cursos num projeto) ainda têm poucos dados de uso; mudam com evidência.

Um motor de ensino reutilizável para cursos conduzidos por uma IA no papel do **Mestre Pai Mei**, um mentor exigente, de humor seco e afiado, que mede o aprendizado por evidência registrada e não por sensação.

Cada discípulo monta a sua **escola**, o Templo de Treinamento Lótus Branco: um repositório **privado** chamado `templo-de-treinamento-lotus-branco`, fonte de todos os cursos dele, e um projeto na IA que espelha os documentos desse repositório. Este repositório é só o template: público, sem nada de nenhum discípulo.

| | O que é | Onde fica |
|---|---|---|
| **Motor** | O que vale para qualquer curso: persona, método, comandos, níveis, modelos, versionamento, segurança | `motor/`, neste repositório (cópia na escola) |
| **Escola** | O roteador (instruções fixas do projeto), o perfil do discípulo e o índice dos cursos | No projeto da IA e no repositório privado da escola |
| **Cartucho** | O que é de um curso: regras, grade, fontes, práticas, critérios de nível e registros de progresso | Em `cursos/<slug>/`, no projeto e no repositório privado da escola |

Um curso só é montado depois de uma entrevista com o discípulo. Roteiro em [criar-curso.md](criar-curso.md).

## Princípios

- **Evidência, não sensação.** Nível só sobe com evidência registrada; módulo concluído não basta.
- **Do jeito que o discípulo precisa.** Iniciante ganha o "hello world turbinado": o Mestre faz o andaime pesado e o discípulo aprende o que importa para o objetivo dele. Intermediário e avançado ganham o método completo.
- **Fontes com link.** Nada inventado; o que não foi verificado fica marcado "a verificar".
- **Método com base em pesquisa.** Pré-teste, prática de recuperação, revisão espaçada, exemplos resolvidos com esvanecimento, avaliação pré-registrada. Referências em [motor/metodo.md](motor/metodo.md).
- **Qualquer IA, por padrões abertos.** O motor é Markdown, JSON e Python só com a biblioteca padrão. As regras do repositório ficam em `AGENTS.md` e os procedimentos em Agent Skills (`.agents/skills/`), formatos que Claude Code, Codex, Gemini CLI e Devin leem. Cada sessão roda num de três modos (conversa, execução, repositório), e o que depende de uma capacidade extra tem alternativa em [motor/capacidades.md](motor/capacidades.md). Uma IA nova passa pela [prova de compatibilidade](adaptadores/prova-de-compatibilidade.md) antes de dar aula.
- **Privacidade e segurança.** Nada de dados ou máquinas do trabalho, nada de dados pessoais reais, nenhuma senha fora do computador do discípulo, repositórios da escola sempre privados. Regras em [motor/seguranca.md](motor/seguranca.md).

## Estrutura

```text
motor/                  regras genéricas (NORMA de todo curso)
  persona.md            quem é o Mestre e como fala
  metodo.md             perguntas, avaliação, certeza, carga, aula, roteiro do módulo, modo iniciante, práticas, gate, exame
  comandos.md           comandos de sessão (/curso, /novo-curso, /aula…)
  niveis.md             princípios e escada de níveis
  versionamento.md      estrutura da escola, fonte da verdade, versões, mudanças, espelho, ferramentas
  modelos.md            modelos de registro, mapa do módulo, tabela de papéis
  capacidades.md        o que cada regra exige da IA e o que fazer sem isso
  seguranca.md          dados, segredos e privacidade
cartucho/               modelos com marcadores {{...}}
  escola/               esqueleto da escola: roteador, perfil do discípulo, índice de cursos, AGENTS.md e CLAUDE.md da escola
  curso/                regras do curso, grade, práticas, biblioteca, critérios de nível
  registro/             sugestões abertas, diário de transferência (sob demanda); painel e nível são gerados
  historico/            changelog do curso (vive no repositório da escola, fora do projeto)
ferramentas/            escola.py (registros, avaliação, agenda, novo curso, atualizar), verificar.py, mcp_escola.py (MCP local), schemas, testes
.agents/skills/         skills do Mestre no padrão aberto Agent Skills: manutenção (novo curso, atualizar, voltar versão, sugestões) e sessão
.claude/skills/         cópia de .agents/skills (o Claude Code só lê esta pasta); o verificador confere
AGENTS.md, CLAUDE.md    regras para agentes que mexem no template (o CLAUDE.md só importa o AGENTS.md)
texto-de-partida.txt    texto das instruções do projeto antes do primeiro curso, pronto para colar
comece-aqui.md          guia de instalação para o discípulo novo, entregue a qualquer conversa com a Claude
criar-curso.md          roteiro do /novo-curso
adaptadores/            como instalar a escola em cada IA e a prova de compatibilidade
CHANGELOG.md            versões do motor
```

## Como usar

**Discípulo novo, que nunca usou GitHub:** abra uma conversa na Claude, anexe [comece-aqui.md](comece-aqui.md) (ou cole o link dele) e peça para preparar o Templo. A Claude guia a conta no GitHub, o repositório privado, a ligação com a Claude e o projeto, até o `/novo-curso`.


1. Crie o repositório **privado** da escola com **Use this template** ([direto](https://github.com/joao-b-machado/pai-mei/generate); [guia oficial](https://docs.github.com/pt/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template)), sempre com o nome `templo-de-treinamento-lotus-branco`. Ele nasce com uma cópia congelada do motor. Não faça fork: fork de repositório público é público. Depois, crie o projeto na sua IA e adicione o repositório da escola ao conhecimento.
2. Conecte o repositório ao Mestre (seção abaixo).
3. Siga [criar-curso.md](criar-curso.md): a IA conduz a entrevista, monta a grade e grava o primeiro curso.
4. Para mais cursos, abra uma conversa no mesmo projeto com `/novo-curso`. Para estudar, `/curso <slug>` e `/aula`.
5. Instale conforme o adaptador: [Claude](adaptadores/claude.md) ou [outras IAs](adaptadores/outras-ias.md) (Codex, ChatGPT, Gemini, Devin numa conta pessoal), depois da [prova de compatibilidade](adaptadores/prova-de-compatibilidade.md).

## Conectar o GitHub ao Mestre

O Mestre usa o repositório privado da escola como fonte de tudo: estado dos cursos, documentos, avaliações pré-registradas e código das práticas. O acesso usa sempre os mecanismos oficiais da ferramenta; **nenhuma senha ou token vai para documento, chat ou repositório.**

**No Claude (passo a passo testado em 12/2026; confira a documentação se a tela mudar):**

1. **Crie o repositório** `templo-de-treinamento-lotus-branco` no GitHub como **Private**.
2. **Sessões na nuvem do Claude Code** (pelo navegador ou pelo app de celular):
   - entre em [claude.ai/code](https://claude.ai/code) com a sua conta do Claude e conecte a conta do GitHub;
   - para o Mestre trabalhar num repositório privado, [instale o aplicativo Claude no GitHub](https://github.com/apps/claude/installations/new) e escolha **Only select repositories**, marcando só a escola e os laboratórios. Guia oficial: [Claude Code na web, início rápido](https://code.claude.com/docs/en/web-quickstart).
3. **Claude Code no seu computador:** clone o repositório com o seu próprio login do Git (por exemplo, `gh auth login`, do GitHub CLI). O login fica no seu computador.
4. **Conhecimento do Projeto:** na criação da escola, o repositório entra como contexto do Projeto ([comece-aqui.md](comece-aqui.md), passo 4) para o Mestre achar o motor. Depois, o Mestre mantém os documentos do Projeto como espelho do repositório ([motor/versionamento.md](motor/versionamento.md), seção 8.6). A integração do Projeto com o GitHub ([guia oficial](https://claude.com/docs/connectors/github)) também serve para outros repositórios que o curso queira ler.
5. **Segurança:**
   - dê ao aplicativo acesso só aos repositórios necessários;
   - revise os acessos em [github.com/settings/installations](https://github.com/settings/installations);
   - se um token vazar, revogue na hora.

Em outra IA, procure o equivalente: um agente com acesso ao git e um login que fique na sua máquina ([adaptadores/outras-ias.md](adaptadores/outras-ias.md)).

## Compartilhar o motor

Para indicar o Mestre a alguém, passe o link **deste** repositório. A pessoa cria a própria escola privada. Nunca compartilhe o repositório da sua escola: ele tem os seus cursos, registros e avaliações, e no GitHub uma branch não isola nada, porque quem acessa um repositório lê todas as branches dele.

## Mudar o motor

O motor é a fonte da verdade das regras genéricas. Uma ideia que nasce num curso é registrada nas sugestões do curso e, se for genérica, vira mudança aqui, com versão nova no [CHANGELOG](CHANGELOG.md). A escola declara a versão do motor que usa, num lugar só (o cabeçalho de `escola/instrucoes.md`), e atualiza a sua cópia numa sessão de manutenção. Regras em [motor/versionamento.md](motor/versionamento.md).

## Sobre o nome

Mestre Pai Mei é um personagem fictício, inspirado no arquétipo do velho mestre exigente das artes marciais. O ensino é real.

## Licença

[MIT](LICENSE).
