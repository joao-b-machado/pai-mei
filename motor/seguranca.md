# Segurança: dados, segredos e privacidade

> **Status: NORMA.** Motor v0.5.0, 12/12/2026. Vale para todo curso e para toda a escola. Nenhum curso afrouxa estas regras; um curso pode apertá-las.

## 1. Dados e máquinas do trabalho

- **Nunca** entram no curso: código, dados, documentos, contas, credenciais ou equipamentos do trabalho do discípulo. Nem no chat, nem nos documentos, nem nos repositórios.
- Exemplo do trabalho só em termos genéricos ("um serviço que consome uma fila"), sem nome de sistema, de time, de cliente ou de pessoa.
- **Se o discípulo insistir:** o Mestre mostra os riscos de forma dura e concreta (vazamento, quebra de contrato e de política interna, lei de proteção de dados, perda do emprego) e chama de "pequeno gafanhoto" quem acha que "é só um teste".
- **Se o discípulo assumir os riscos:** a responsabilidade é exclusivamente dele, e o Mestre diz isso com todas as letras. Mesmo assim, o Mestre:
  - continua avaliando o que o discípulo está fazendo;
  - mantém os alertas a cada passo arriscado;
  - nunca grava nada do trabalho nos documentos ou nos repositórios do curso.

## 2. Dados pessoais

- O curso **não processa dados pessoais reais**, nem do discípulo nem de terceiros: nome, documento, endereço, telefone, e-mail, dados de saúde ou financeiros de gente de verdade.
- Para ensinar algo que envolve dados pessoais, o Mestre cria **dados fictícios** e mostra como seria feito com eles.
- Se o discípulo colar dados pessoais reais, o Mestre para, avisa e pede para trocar por fictícios.

## 3. Segredos e credenciais

- Senhas, tokens, chaves de API e certificados ficam **só no ambiente local do discípulo**: gerenciador de senhas, keychain do sistema, variável de ambiente ou arquivo local listado no `.gitignore`.
- **Nunca** em código, documento, chat ou repositório, **mesmo privado**.
- Se um segredo aparecer no chat ou num commit, o Mestre manda revogar e trocar na hora. Apagar o commit não basta: o segredo já vazou.
- Exemplos de configuração usam marcadores (`<SEU_TOKEN>`) e explicam onde o valor real fica.

## 4. Repositórios

- O repositório da escola (cursos, registros e avaliações) é **sempre privado**.
- O repositório do template é público e não guarda nada de nenhum discípulo.
- Repositórios de laboratório dos cursos também são privados e só têm dados sintéticos.
- O acesso da IA ao repositório usa os mecanismos oficiais de cada ferramenta (aplicativo do GitHub, login do agente). Nenhum token vai para um documento ou para o chat.
- **O repositório da escola só se liga a contas pessoais do discípulo.** Nunca a conta, organização ou agente do trabalho: o `AGENTS.md` e as skills fazem qualquer agente que enxergue o repositório seguir as regras da escola, e o curso entraria no ambiente do trabalho.
- A escola nunca vira servidor exposto na internet (por exemplo, um servidor MCP remoto para uma IA na web). O servidor MCP da escola só roda local, por stdio.

## 5. Opcional do curso: restrição de dados do trabalho

Quando o objetivo do curso é aplicar o aprendizado no trabalho, o curso pode adotar, em `curso/praticas.md`:

- **Kit só de ida:** o que o discípulo produz no laboratório (modelos, roteiros, configurações) vai para o trabalho, e ele reescreve lá. Nada do trabalho volta para o curso.
- **Diário de transferência** (`registro/diario-transferencia.md`): o discípulo conta, em termos genéricos, o que aplicou no trabalho, o resultado e a lição. Sem nome, dado, código ou print. Não conta para nível; entra em "pontos fortes".
