# Adaptador: outras IAs

> **Status: NORMA.** Motor v0.5.0, 12/12/2026. Fora do Claude, nada foi testado ainda com aula de verdade: cada IA só entra como "funciona" depois da [prova de compatibilidade](prova-de-compatibilidade.md). Relatos de uso entram como sugestão no template.

O motor é Markdown, JSON e Python só com a biblioteca padrão. A parte presa a uma ferramenta é a casca, e ela segue padrões abertos: `AGENTS.md` para as regras do repositório e Agent Skills (`.agents/skills/`) para os procedimentos. Qualquer IA serve se tiver, no mínimo:

1. **Instruções fixas** que valem em toda conversa (o roteador `escola/instrucoes.md`, preenchido a partir do modelo do template).
2. **Documentos de referência** que a IA lê quando precisa (`motor/`, `escola/` e `cursos/<slug>/…`).
3. **Um jeito de atualizar os registros.** Se a IA não grava documentos, o Mestre entrega o rascunho no chat ([motor/versionamento.md](../motor/versionamento.md), seção 8.6), e uma sessão com terminal o aplica.

O que vale em cada caso está nos três modos de [motor/capacidades.md](../motor/capacidades.md#modos-de-operação): conversa, execução e repositório.

## Por IA

Consultado em 12/12/2026. "Esperado" é o que a documentação promete; o modo só vale depois da prova.

| IA | Roteador | Skills | Modo esperado | Observação |
|---|---|---|---|---|
| Claude (projeto e Claude Code) | Instruções do projeto; na CLI, `AGENTS.md` pelo import do `CLAUDE.md` | `.claude/skills/` (cópia) | Repositório | Testado. Guia em [adaptadores/claude.md](claude.md) |
| Codex (CLI ou nuvem), da OpenAI | `AGENTS.md` na raiz | `.agents/skills/` ([OpenAI Codex: skills](https://developers.openai.com/codex/skills)) | Repositório | Login do Codex no computador do discípulo; nunca chave de API no repositório |
| ChatGPT, projeto no chat | Instruções do projeto | Não se aplica no chat (a verificar) | Conversa; Execução se a análise de dados rodar sobre os arquivos do projeto (a verificar) | Rascunho no chat. MCP só com servidor remoto: não serve à escola (seção "MCP local") |
| Gemini CLI | `GEMINI.md` por padrão; `AGENTS.md` por configuração (a verificar) | `.agents/skills/` ou `.gemini/skills/` ([Gemini CLI: skills](https://geminicli.com/docs/cli/creating-skills/)) | Repositório | |
| Gem, no app do Gemini | Instruções do Gem | Não se aplica (a verificar) | Conversa | Limite de arquivos por Gem (a verificar): veja "Projeto por curso" abaixo |
| Devin, só em conta pessoal | `AGENTS.md` ([Devin: AGENTS.md](https://docs.devin.ai/onboard-devin/agents-md)) | `.agents/skills/` (recomendado) e `.claude/skills/` ([Devin: skills](https://docs.devin.ai/product-guides/skills)) | Repositório | Lê as duas pastas: a mesma skill pode aparecer duas vezes (a verificar). **Nunca a conta do trabalho** ([motor/seguranca.md](../motor/seguranca.md)) |
| Modelo local (Ollama e afins) | Pelo agente de terminal que o usa, se ele ler `AGENTS.md` | Pelo agente | Repositório, se o agente tiver terminal | Modelo pequeno tende a falhar nas regras longas: a prova decide |

## Como mapear

| Peça do template | O que procurar na sua IA |
|---|---|
| Instruções do projeto | Instruções personalizadas de um projeto, assistente ou espaço de trabalho |
| Documentos | Arquivos ou base de conhecimento anexados ao projeto |
| Sessão com repositório e execução | Agente de terminal ou ambiente com git e execução de código |
| Regras do repositório | `AGENTS.md` na raiz da escola; se o agente só ler outro nome, um arquivo dele com a mesma linha de import ou uma cópia conferida |
| Procedimentos (skills) | `.agents/skills/`; se o agente só ler outra pasta, uma cópia, como a de `.claude/skills/` |

## MCP local

`ferramentas/mcp_escola.py` é um servidor MCP local, por stdio, só com a biblioteca padrão do Python. Ele expõe as operações de sessão do `escola.py` (conferir, verificar, revisões, registrar, abrir e revelar avaliação) para clientes que aceitam servidor local: apps de desktop e agentes de terminal. Não abre porta, não usa token, não guarda estado próprio e não faz commit. Testado em 12/12/2026 com o cliente oficial do SDK Python do MCP.

Configuração no app de desktop do Claude, no arquivo de configuração do app (outros clientes usam outro arquivo e outro formato: confira a documentação do seu):

```json
{
  "mcpServers": {
    "escola": {
      "command": "python3",
      "args": ["<caminho da escola>/ferramentas/mcp_escola.py"]
    }
  }
}
```

**ChatGPT na web:** não serve. O ChatGPT só aceita servidor MCP remoto, em HTTPS ([OpenAI: developer mode](https://developers.openai.com/api/docs/guides/developer-mode)), e expor a escola na internet é proibido ([motor/seguranca.md](../motor/seguranca.md)).

## Cuidados

- **Tamanho:** algumas IAs limitam o tamanho das instruções fixas. As instruções do cartucho foram escritas curtas de propósito; o detalhe fica nos documentos.
- **Leitura dos documentos:** confirme que a IA lê o documento inteiro, e não só trechos recuperados por busca. Se ela só recupera trechos, peça a leitura explícita do painel do curso ativo no início de cada sessão, sempre pelo caminho completo (`cursos/<slug>/…`), para não misturar cursos.
- **Projeto por curso (única exceção a "um projeto por escola"):** se a sua IA não aguenta muitos documentos num projeto só, crie um projeto por curso, cada um com o roteador, `motor/`, `escola/` e **só a pasta do próprio curso**. Nunca dois projetos com o mesmo curso. O repositório da escola continua um só.
- **Sem integração com o GitHub:** baixe o repositório da escola (**Code → Download ZIP**) e anexe os arquivos como documentos. Ao atualizar o motor, troque os arquivos à mão, guiado pelo Mestre ([motor/versionamento.md](../motor/versionamento.md), seção 8.3).
- **Rascunho no chat:** na IA que não grava no projeto, o Mestre entrega o REGISTRO como `rascunhos/<slug>-<aaaa-mm-dd>.json`. Grave o arquivo no repositório pela página do GitHub (**Add file → Create new file**) ou cole na próxima sessão com terminal.
- **Segurança:** as regras de [motor/seguranca.md](../motor/seguranca.md) valem em qualquer IA. Nenhum token vai para as instruções ou para os documentos, e a escola nunca se liga a conta ou agente do trabalho.
- **Capacidades:** antes do /novo-curso, diga à IA o que ela consegue fazer (executar código, acessar o repositório, buscar na web), para ela escolher o modo e aplicar as alternativas de [motor/capacidades.md](../motor/capacidades.md).
