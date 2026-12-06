# Adaptador: outras IAs

> **Status: NORMA.** Motor v0.1, 06/12/2026. Ainda não testado fora do Claude; relatos de uso entram como sugestão no template.

O motor é markdown puro e não depende de nenhuma ferramenta específica. Qualquer IA serve se tiver, no mínimo:

1. **Instruções fixas** que valem em toda conversa (o texto de `curso/instrucoes.md`, preenchido a partir de `cartucho/curso/instrucoes.md`).
2. **Documentos de referência** que a IA lê quando precisa (`motor/`, `curso/`, `registro/`, `historico/`).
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
- **Leitura dos documentos:** confirme que a IA lê o documento inteiro, e não só trechos recuperados por busca. Se ela só recupera trechos, peça a leitura explícita do painel no início de cada sessão.
- **Capacidades:** antes do /novo-curso, diga à IA o que ela consegue fazer (executar código, acessar o repositório, buscar na web), para ela aplicar as alternativas de [motor/capacidades.md](../motor/capacidades.md).
