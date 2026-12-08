# Adaptador: outras IAs

> **Status: NORMA.** Motor v0.2.16, 08/12/2026. Ainda não testado fora do Claude; relatos de uso entram como sugestão no template.

O motor é markdown puro e não depende de nenhuma ferramenta específica. Qualquer IA serve se tiver, no mínimo:

1. **Instruções fixas** que valem em toda conversa (o roteador `escola/instrucoes.md`, preenchido a partir do modelo do template).
2. **Documentos de referência** que a IA lê quando precisa (`motor/`, `escola/` e `cursos/<slug>/…`).
3. **Um jeito de atualizar os registros.** Se a IA não grava documentos, ela entrega no fim da sessão o texto novo de cada registro, e o discípulo substitui à mão.

## Como mapear

| Peça do template | O que procurar na sua IA |
|---|---|
| Instruções do projeto | Instruções personalizadas de um projeto, assistente ou espaço de trabalho |
| Documentos | Arquivos ou base de conhecimento anexados ao projeto |
| Sessão com repositório e execução | Agente de terminal ou ambiente com git e execução de código |
| Arquivo de regras do repositório | O arquivo de instruções que o agente de terminal lê na raiz do repositório |

## Cuidados

- **Tamanho:** algumas IAs limitam o tamanho das instruções fixas. As instruções do cartucho foram escritas curtas de propósito; o detalhe fica nos documentos.
- **Leitura dos documentos:** confirme que a IA lê o documento inteiro, e não só trechos recuperados por busca. Se ela só recupera trechos, peça a leitura explícita do painel do curso ativo no início de cada sessão, sempre pelo caminho completo (`cursos/<slug>/…`), para não misturar cursos.
- **Projeto por curso (única exceção a "um projeto por escola"):** se a sua IA não aguenta muitos documentos num projeto só, crie um projeto por curso, cada um com o roteador, `motor/`, `escola/` e **só a pasta do próprio curso**. Nunca dois projetos com o mesmo curso. O repositório da escola continua um só.
- **Sem integração com o GitHub:** baixe o repositório da escola (**Code → Download ZIP**) e anexe os arquivos como documentos. Ao atualizar o motor, troque os arquivos à mão, guiado pelo Mestre ([motor/versionamento.md](../motor/versionamento.md), seção 9.5).
- **Segurança:** as regras de [motor/seguranca.md](../motor/seguranca.md) valem em qualquer IA. Nenhum token vai para as instruções ou para os documentos.
- **Capacidades:** antes do /novo-curso, diga à IA o que ela consegue fazer (executar código, acessar o repositório, buscar na web), para ela aplicar as alternativas de [motor/capacidades.md](../motor/capacidades.md).
