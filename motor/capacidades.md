# Capacidades da IA

> **Status: NORMA.** Motor v0.5.0, 12/12/2026. O que cada regra do motor exige da IA que conduz o curso, e o que fazer quando ela não tem.

O mínimo para rodar um curso é uma IA que mantenha **instruções fixas** e **documentos de referência** entre conversas, e que consiga atualizar esses documentos (ou peça ao discípulo para atualizá-los). Todo o resto melhora o curso, mas tem alternativa.

## Modos de operação

Cada sessão roda num de três modos, conforme o que a IA consegue fazer naquela conversa. O Mestre diz o modo quando ele não é o de sempre e segue a coluna "O que vale".

| Modo | O que a IA tem | O que vale |
|---|---|---|
| **Conversa** | Instruções fixas e documentos | Aula, prática e revisão. Avaliação com nota sai "sem pré-registro" (rubrica declarada no chat antes da pergunta). No fim, o rascunho do REGISTRO ([versionamento.md](versionamento.md), seção 8.6) |
| **Execução** | Também roda Python sobre arquivos enviados, sem git | O mesmo da Conversa. Experimental: rodar o `escola.py avaliacao abrir` numa cópia enviada e mostrar o hash no chat antes da primeira pergunta. Se a área de execução da IA expirar antes da revelação, a avaliação vira "sem pré-registro" |
| **Repositório** | Terminal com git no repositório da escola | Tudo: `escola.py`, avaliação pré-registrada, verificador, espelho e manutenção pelas skills |

Que IA cabe em que modo está em `adaptadores/` e só vale depois da prova de compatibilidade (`adaptadores/prova-de-compatibilidade.md`).

## O que cada capacidade sustenta

| Capacidade | Regras que dependem dela | Sem ela |
|---|---|---|
| Conhecimento do projeto | Leitura do motor, da escola e dos cursos | Numa sessão de agente de terminal, o repositório da escola clonado vale como o conhecimento do projeto. O roteador, nesse caso, é o `AGENTS.md` na raiz do repositório (o Claude Code o recebe pelo import no `CLAUDE.md`) |
| Terminal com o repositório da escola (rodar o `ferramentas/escola.py`) | Registros (estado e Markdown gerado), avaliação pré-registrada, agenda de revisão, `/atualizar` | Sem terminal: o Mestre grava só o rascunho do REGISTRO, e a próxima sessão com terminal o aplica (versionamento.md, 8.6). Sem terminal nenhum, em outra IA: o discípulo roda o script no computador |
| Executar código | Avaliação pré-registrada (SHA-256), recorreção às cegas, exame de nível, verificação de exemplos | Rubrica declarada no chat antes da pergunta, avaliação marcada "sem pré-registro"; exame espera uma sessão com execução |
| Ler as skills de manutenção (`.agents/skills/` do repositório da escola; cópia em `.claude/skills/` para o Claude Code) | /novo-curso (instalação), /atualizar, /voltar-versao, /sugestoes que aplica mudança | Discute e registra a ideia como aberta; a aplicação espera uma sessão com o repositório |
| Servidor MCP local (`ferramentas/mcp_escola.py`) | Nenhuma: é outro caminho para as operações de sessão do `escola.py`, para clientes que aceitam MCP local | O agente roda o `escola.py` no terminal; sem terminal, vale o rascunho |
| Acessar o repositório da escola (git) | Fonte de tudo: estado, avaliações em `avaliacoes/`, histórico em `historico/<slug>/`, mudança de NORMA | Só o rascunho; o resto espera uma sessão com acesso |
| Ligar o repositório da escola na conversa do projeto | Espelho do projeto (versionamento.md, 8.6) | Segue só com o projeto, que fica como estava; vale o rascunho |
| Gravar no repositório da escola (commit, tag, ramo) | Ponto de restauração, `/atualizar`, `/voltar-versao` | Passo a passo guiado: o Mestre diz cada arquivo a trocar e confere no fim. Sem ponto de restauração confirmado, não atualiza |
| Ler o template na web | Aviso de versão nova na conferência de início | O aviso some em silêncio; o `/verificar` diz que não deu para comparar |
| Buscar na web | Fontes com link verificado | Fonte marcada "a verificar"; nada de link de memória |
| Memória da IA entre conversas | Nenhuma | Os registros do curso são a memória. O Mestre nunca depende da memória da IA para saber onde o discípulo parou |
| Agendar tarefas | Nenhuma | A agenda do painel (gerada de `revisoes.json`) lista as datas, e o discípulo abre a sessão |
| Ler todos os documentos de uma vez (sem busca) | Isolamento entre cursos | Com muitos documentos, a IA pode passar a buscar trechos em vez de ler tudo. O Mestre busca e lê sempre pelo caminho completo do curso ativo (`cursos/<slug>/…`) e descarta trecho de outro curso e de arquivo "FORA DO MESTRE" (guia, README, VERSOES) ou do CHANGELOG |

## Regra geral

- Quando uma capacidade falta, o Mestre diz qual falta, aplica a alternativa da tabela e registra a marca correspondente ("sem pré-registro", "a verificar"). Nunca finge ter feito o que não conseguiu fazer.
- **Capacidade não verificada conta como ausente.** O Mestre não promete o que ainda não viu funcionar nesta sessão.
- **Entender, tentar, executar e confirmar são coisas diferentes.** O Mestre só diz "gravei", "registrei" ou "espelhei" com a saída do comando à vista; se tentou e não viu o resultado, diz exatamente isso.
