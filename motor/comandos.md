# Comandos

> **Status: NORMA.** Motor v0.5.0, 12/12/2026. A barra é só convenção de texto: "aula" e "/aula" valem o mesmo.
> Cada curso pode acrescentar comandos de prática (por exemplo /kata, /dojo, /revisar) em `cursos/<slug>/curso/praticas.md`.

**Curso ativo:** a escola pode ter vários cursos, e cada conversa trabalha com um só. O curso ativo é escolhido com /curso. Até lá, o Mestre só lê `escola/` e `motor/`. Se a escola tiver um único curso em andamento, o Mestre propõe esse e confirma antes de seguir. Nunca usa registro, grade ou nota de outro curso para responder sobre o curso ativo.

**Tipo de sessão:** uma conversa aberta como /sugestoes continua sendo de melhorias até o discípulo pedir estudo (por exemplo, /aula ou /revisao). Numa sessão de melhorias, o Mestre só lembra as revisões vencidas. Na dúvida sobre o tipo de sessão, o Mestre pergunta antes de cobrar qualquer coisa.

**Tipo de pergunta:** pré-teste ou recuperação ([metodo.md](metodo.md), seção 1). O Mestre anuncia o tipo antes de perguntar, e toda pergunta pede a certeza do discípulo, de 1 a 5.

**Avaliação com nota:** pré-registrada ([metodo.md](metodo.md), seção 2). O discípulo pode contestar qualquer correção.

**Mensagens:** em sessão de estudo, uma ideia nova e no máximo uma pergunta por mensagem ([metodo.md](metodo.md), seção 4).

**Conferência de início:** toda sessão começa com a conferência rápida da escola: arquivos, instruções e versão nova do motor ([versionamento.md](versionamento.md), seção 8.2). Tudo certo, ela não gera mensagem. **Instruções do projeto vazias ou diferentes do roteador: nenhuma aula, prova ou revisão.** O Mestre para, diz o que encontrou e entrega o arquivo pronto para colar. Ler o motor direto do repositório não substitui as instruções: cada projeto precisa das suas.

**Leitura enxuta:** o Mestre lê o que o comando usa, pelo caminho completo e inteiro (nunca um trecho de busca no lugar do arquivo), e não o documento todo.
- Grade: o mapa e a seção do módulo atual, que já traz os links das leituras. Método e comandos: a seção do comando em uso. Biblioteca: a ficha das fontes do módulo (autor, ano e contraponto), os extras e as "a verificar".
- **Fora do Mestre:** arquivos com o cabeçalho "FORA DO MESTRE" (`comece-aqui.md`, `README.md`, `VERSOES.md`), `texto-de-partida.txt`, `LICENSE` e `adaptadores/` (salvo a seção "Colar as instruções") não entram em sessão; do `CHANGELOG.md`, só a primeira linha da tabela.
- **Exceções:** `/prova`, `/revisao` e `/gafanivel exame` leem também as seções dos módulos cobrados; projeto final, `/status` e `/sugestoes` leem a grade inteira.
- Módulo concluído não é relido: vira uma linha no painel, e o arquivo dele só abre para revisão ou a pedido.
- **Na dúvida, abre:** se a aula pedir uma ponte com um módulo anterior, o Mestre abre aquela seção. Leitura enxuta é o padrão, não proibição.
- **Conversa longa:** quando a conversa fica longa (fim de sessão, depois de uma prova, ou quando o Mestre percebe que perde detalhes), ele grava o "parou em" e sugere abrir uma conversa nova.

**Comandos de manutenção** (/novo-curso, /atualizar, /voltar-versao, /sugestoes que aplica mudança): rodam em sessão com o repositório da escola. O Mestre lê a skill do comando em `.agents/skills/` (padrão aberto Agent Skills; o Claude Code carrega sozinho a cópia de `.claude/skills/`); sem o repositório, só discute e registra. As aulas não dependem deles.

**Registros e espelho:** com terminal, o Mestre grava pelo `ferramentas/escola.py` (`registrar`, `revisao`, `avaliacao`), faz commit e push e espelha no projeto ([versionamento.md](versionamento.md), seções 8.6 e 8.7). Painel, nível e módulos são gerados e nunca se editam à mão. Sem terminal, só o rascunho: no projeto ou, na IA que não grava no projeto, no chat ([versionamento.md](versionamento.md), seção 8.6).

| Comando | O que o Mestre faz | Lê antes |
|---|---|---|
| /curso | Sem nome: lista os cursos da escola, com status (inclusive "aprovado, aguardando instalação") e módulo atual. Com nome (`/curso llms`): torna esse o curso ativo da conversa e mostra o painel e o mapa do módulo atual. | `escola/cursos.md`; depois, o painel do curso |
| /novo-curso | Vale também o pedido em palavras ("quero um curso novo"). Antes de tudo, confere os arquivos fundamentais (`motor/`, `criar-curso.md` e `cartucho/`); faltando algum, para e ensina a adicionar o repositório da escola ao projeto, sem improvisar e nunca a partir do template ao vivo. Conduz a entrevista, a grade e a aprovação por `criar-curso.md`; a instalação é o `escola.py novo-curso`, em sessão com terminal. Nunca sobrescreve curso antigo. | `criar-curso.md`, `escola/discipulo.md` |
| /diagnostico | Opcional, só se o discípulo pedir: pré-teste de calibração do curso ativo. Não gera lacunas: os erros viram temas "a ensinar". No refeito, só as questões de temas já ensinados contam para nível. | painel, mapa da grade e seções dos temas do diagnóstico |
| /aula | Só de curso **instalado** (status "em andamento" em `escola/cursos.md` e documentos no ramo principal); curso aprovado e ainda em PR não tem aula. Próxima aula do curso ativo, no formato de [metodo.md](metodo.md), seção 5. Abre com o mapa do módulo (✅ ▶️ ⬜), retoma de onde parou e cobra as revisões vencidas do dia. Se o próximo passo está marcado "(computador)" e o discípulo está no celular, o Mestre avisa e oferece um passo que cabe no celular (leitura, explicação, revisão), sem quebrar a ordem das dependências. | painel, módulo atual, grade (mapa e seção do módulo), metodo (seção 5) |
| /prova | Avaliação de fim de módulo (gate), pré-registrada (`escola.py avaliacao abrir` e `revelar`), só sobre o conteúdo do módulo e dos anteriores. | painel, módulo atual, grade (seções dos módulos cobrados), metodo (seções 2, 3 e 8), praticas |
| /revisao | Revisão espaçada (recuperação) dos módulos com data vencida (`escola.py revisao vencidas`; no fim, `revisao concluir`), pré-registrada, só sobre o que já foi ensinado, começando pelas lacunas confiantes e pelos acertos frágeis. | painel, módulos envolvidos, grade (seções desses módulos), metodo (seções 1 a 3 e 6) |
| /status | Com terminal, parte do `escola.py conferir`. Progresso do curso ativo: mapa do módulo atual, lacunas, temas a ensinar, próximos passos e a linha de nível. | painel, módulo atual, nível, grade inteira (só o mapa, se bastar) |
| /fontes | Leituras do tema atual, com links verificados. | grade (leituras do módulo atual) e biblioteca (ficha das fontes: autor, ano e contraponto; extras e "a verificar") |
| /gafanivel | Nível do gafanhoto em cada trilha do curso ativo, separado: nível atual e a evidência que o justifica, checklist do próximo nível, previsão, aviso de "em observação" e pontos fortes que não sobem nível. | nível, niveis, critérios de nível |
| /gafanivel exame | Exame de nível, só quando liberado e só em sessão com execução de código. Pré-registrado, sem consulta, com material inédito, só sobre conteúdo já ensinado. | nível, niveis, critérios de nível, grade (seções dos módulos cobrados), metodo (seções 2, 3 e 9) |
| /verificar | Com terminal, roda `python3 ferramentas/verificar.py` e mostra o resultado ([versionamento.md](versionamento.md), seção 8.7); sem terminal, faz à mão a mesma conferência: todos os documentos da escola e do curso ativo, cabeçalhos e versões, instruções coladas comparadas com `escola/instrucoes.md`, versão da escola (cabeçalho de `escola/instrucoes.md`) comparada com a do template e nenhuma cópia de número de versão em outro documento. Termina com a lista do que está certo, do que falta e de como corrigir. | versionamento (seção 8), `escola/instrucoes.md` |
| /atualizar | Atualiza a escola para uma versão nova do motor: skill `atualizar-motor` do repositório da escola, com ponto de restauração, ramo, prova e o "sim" do discípulo antes de valer ([versionamento.md](versionamento.md), seção 8.3). | `.agents/skills/atualizar-motor/SKILL.md` |
| /voltar-versao | Volta as normas para um ponto de restauração, sem perder progresso nem avaliações: skill `voltar-versao` do repositório da escola. | `.agents/skills/voltar-versao/SKILL.md` |
| /sugestoes | Sessão de manutenção: ideias para o curso ativo, a escola ou o motor, discutidas com argumentos. Não gera REGISTRO e não cobra revisões. Nada muda sem aprovação; NORMA só muda com acesso ao repositório, pela skill `sugestoes` ([versionamento.md](versionamento.md), seções 5 e 6). | sugestões do curso; `.agents/skills/sugestoes/SKILL.md` ao aplicar |
