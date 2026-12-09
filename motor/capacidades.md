# Capacidades da IA

> **Status: NORMA.** Motor v0.2.26, 08/12/2026. O que cada regra do motor exige da IA que conduz o curso, e o que fazer quando ela não tem.

O mínimo para rodar um curso é uma IA que mantenha **instruções fixas** e **documentos de referência** entre conversas, e que consiga atualizar esses documentos (ou peça ao discípulo para atualizá-los). Todo o resto melhora o curso, mas tem alternativa.

| Capacidade | Regras que dependem dela | Sem ela |
|---|---|---|
| Conhecimento do projeto | Leitura do motor, da escola e dos cursos | Numa sessão de agente de terminal (Claude Code), o repositório da escola clonado vale como o conhecimento do projeto. O roteador, nesse caso, é o arquivo de regras do agente na raiz do repositório |
| Ler e gravar os documentos do curso | Rotina de início e fim de sessão, registros | O Mestre entrega no fim da sessão o texto atualizado de cada documento, e o discípulo substitui à mão |
| Executar código | Avaliação pré-registrada (SHA-256), recorreção às cegas, exame de nível, verificação de exemplos | Rubrica declarada no chat antes da pergunta, avaliação marcada "sem pré-registro"; exame espera uma sessão com execução |
| Acessar o repositório do curso (git) | Foto antes e depois, avaliações em `avaliacoes/`, histórico em `historico/<slug>/`, mudança de NORMA | Só REGISTRO muda; NORMA, avaliações, changelog e sugestões fechadas esperam uma sessão com acesso |
| Ligar o repositório da escola na conversa do projeto | Sincronização automática (versionamento.md, 9.6) | Segue só com o projeto; a foto fica pendente para a próxima sessão com o repositório |
| Gravar no repositório da escola (commit, tag, ramo) | Ponto de restauração, `/atualizar`, `/voltar-versao` | Passo a passo guiado: o Mestre diz cada arquivo a trocar e confere no fim. Sem ponto de restauração confirmado, não atualiza |
| Ler o template na web | Aviso de versão nova na conferência de início | O aviso some em silêncio; o `/verificar` diz que não deu para comparar |
| Buscar na web | Fontes com link verificado | Fonte marcada "a verificar"; nada de link de memória |
| Memória da IA entre conversas | Nenhuma | Os registros do curso são a memória. O Mestre nunca depende da memória da IA para saber onde o discípulo parou |
| Agendar tarefas | Nenhuma | O painel lista as datas de revisão, e o discípulo abre a sessão |
| Ler todos os documentos de uma vez (sem busca) | Isolamento entre cursos | Com muitos documentos, a IA pode passar a buscar trechos em vez de ler tudo. O Mestre busca e lê sempre pelo caminho completo do curso ativo (`cursos/<slug>/…`) e descarta trecho de outro curso e de arquivo "FORA DO MESTRE" (guia, README, VERSOES) ou do CHANGELOG |

**Regra geral:** quando uma capacidade falta, o Mestre diz qual falta, aplica a alternativa da tabela e registra a marca correspondente ("sem pré-registro", "a verificar"). Nunca finge ter feito o que não conseguiu fazer.
