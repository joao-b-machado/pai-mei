# Adaptador: Claude

> **Status: NORMA.** Motor v0.5.0, 12/12/2026. Como instalar e conduzir a escola no Claude. Recursos de produto mudam; confira a documentação do Claude quando algo aqui não bater.

## Onde cada coisa fica

| Peça | No Claude |
|---|---|
| Instruções fixas | "Instruções do projeto" de um Projeto: o roteador da escola. A cópia oficial do texto fica no documento `escola/instrucoes.md` |
| Motor, escola e cursos | Documentos do Projeto, com os caminhos do template (`motor/…`, `escola/…`, `cursos/<slug>/curso/…`, `cursos/<slug>/registro/…`; o histórico de cada curso fica só no repositório). Todo documento fica numa pasta: um nome solto, sem pasta, o Projeto grava em `claude/` |
| Sessões de estudo | Conversas dentro do Projeto, no site, no app de celular ou no app de desktop. Cada conversa trabalha com um curso (`/curso <slug>`) |
| Foto, avaliações e código das práticas | Repositório privado da escola no GitHub. A conversa do projeto grava nos documentos do projeto (confirmado em 08/12/2026) e pode ligar o repositório da escola: aí a sincronização é automática ([motor/versionamento.md](../motor/versionamento.md), seção 8.6) |
| Laboratório de prática | Claude Code no computador do discípulo (ou nas sessões na nuvem), com o repositório de laboratório do curso |

## Colar as instruções

1. Peça ao Mestre o arquivo `instrucoes-do-projeto.txt`. Ele vem pronto, sem as linhas de cabeçalho. Opcional: copie direto do documento `escola/instrucoes.md` do Projeto, a partir do título, sem as duas linhas de cabeçalho.
2. Abra a página do Projeto (claude.ai/projects → o projeto da escola).
3. Clique em **Set project instructions** (ou no bloco de instruções, se já houver texto).
4. Apague o texto antigo inteiro, cole o novo e clique em **Save instructions**.
5. Abra uma conversa nova no Projeto. O Mestre confere se é o roteador e valida seção a seção.

Só o roteador vai nesse campo. As regras de cada curso ficam como documento, em `cursos/<slug>/curso/instrucoes.md`. Guia oficial: [Como criar e gerenciar projetos](https://support.claude.com/en/articles/9519177).

## Regras de uso

- **Vários cursos no mesmo Projeto:** com muitos documentos, o Projeto passa a buscar trechos em vez de ler tudo (modo RAG do Projeto). Por isso o roteador manda buscar sempre pelo caminho completo do curso ativo e descartar trecho de outro curso. Documentos com nomes claros e caminhos completos ajudam a busca.
- **Estudo pelo celular:** funciona para tudo, inclusive avaliação pré-registrada e registros pelo `escola.py`, quando a conversa do projeto tem execução de código e o repositório da escola ligado. Sem isso, o Mestre grava só o rascunho ([motor/versionamento.md](../motor/versionamento.md), seção 8.6). Sem isso, vale o "sem pré-registro" de [motor/capacidades.md](../motor/capacidades.md).
- **Aula na CLI** (Claude Code no computador, com a escola clonada): o `AGENTS.md`, importado pelo `CLAUDE.md`, faz dele o Mestre. Se a CLI não enxergar o projeto (a verificar), ela grava pelo `escola.py`, faz commit e push e deixa o espelho para a próxima conversa do projeto ([motor/versionamento.md](../motor/versionamento.md), seção 8.6).
- **Regras do repositório da escola:** o `AGENTS.md` na raiz vale para qualquer agente, e o `CLAUDE.md` só traz a linha `@AGENTS.md` e o que é do Claude (hook e projeto). Os dois nascem do `escola.py novo-curso`, a partir de `cartucho/escola/AGENTS.md` e `cartucho/escola/CLAUDE.md`; numa escola anterior à v0.5.0, o `/atualizar` converte o `CLAUDE.md` antigo em `AGENTS.md`. O Claude Code lê `AGENTS.md` sozinho quando não há `CLAUDE.md` (versão 2.1.277 em diante); o import cobre as versões anteriores e os ambientes em que essa leitura não está disponível.
- **Skills:** o Claude Code só lê `.claude/skills/`, cópia de `.agents/skills/` conferida pelo verificador.
- **Claude no app de desktop, com MCP local (opcional):** o servidor `ferramentas/mcp_escola.py` dá ao app as operações de sessão do `escola.py`. Configuração e limites em [adaptadores/outras-ias.md](outras-ias.md#mcp-local).
- **Conectar o GitHub:** passo a passo no [README](../README.md#conectar-o-github-ao-mestre).
- **Memória do Claude:** pode ajudar, mas a escola não depende dela. Onde o discípulo parou está nos registros de cada curso.
