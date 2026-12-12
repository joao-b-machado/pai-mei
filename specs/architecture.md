# Arquitetura de referência

> **Status: PROPOSTA.** Arquitetura-alvo incremental para o PAI-MEI.

## 1. Visão em camadas

```text
Interfaces de IA e pessoas
  ChatGPT | Claude | Gemini | agentes locais | CLI humana
                    |
             Adaptadores
       MCP | REST | skills | CLI
                    |
        Contratos e autorização
       identidade | capacidades | políticas
                    |
             Serviços
  escola | curso | sessão | avaliação | revisão
                    |
              Core
 pedagogia | progressão | validação | auditoria
                    |
       Persistência e eventos
 estado | cursos | avaliações | histórico
                    |
       Exportação e continuidade
```

O diagrama representa separação lógica. Não exige microserviços nem implantação distribuída.

## 2. Camadas e responsabilidades

### Núcleo pedagógico (core)

Contém regras independentes de fornecedor: método, gates, critérios de domínio, avaliação, retenção, segurança e governança. Deve ser determinístico sempre que a regra puder ser expressa por código. Julgamentos pedagógicos do Mestre são limitados por essas regras e precisam de evidências.

### Contratos

Define schemas, identificadores, versões, erros, permissões, eventos e semântica de operações. Os contratos são a fronteira estável entre clientes e serviços.

### Serviços de aplicação

Orquestram casos de uso, aplicam autorização, validam entradas, controlam transações, idempotência, concorrência e auditoria. Não duplicam regras pedagógicas em adaptadores.

### Adaptadores

Traduzem as capacidades e o protocolo de cada IA. Não possuem autoridade para gravar diretamente arquivos oficiais ou ignorar validações. Um adaptador sem escrita deve operar em modo de proposta/rascunho.

### Infraestrutura

Fornece armazenamento, Git, execução, backups, agendamento, observabilidade e distribuição. A escolha inicial deve favorecer simplicidade operacional e baixo custo.

## 3. Componentes de implantação

| Componente | Papel | Diretriz |
|---|---|---|
| `pai-mei-core` | Regras e validações de domínio | Biblioteca reutilizável |
| `pai-mei-cli` | Interface humana/local | Preservar e evoluir `escola.py` |
| `pai-mei-api` | Serviço HTTP | Introduzir após contratos estáveis |
| `pai-mei-mcp` | Servidor MCP | Adaptador fino sobre os mesmos serviços |
| `pai-mei-storage` | Persistência e histórico | Começar simples; transações explícitas |
| `pai-mei-adapters` | Integrações de IA | Uma pasta/pacote por plataforma |

Os nomes são rótulos arquiteturais propostos; não determinam nomes de pacotes ou processos.

## 4. Decisões e limites

1. **Monólito modular primeiro.** API e MCP devem chamar o mesmo core; não iniciar com microserviços.
2. **CLI permanece.** O fluxo local continua útil offline e para manutenção.
3. **Git é transporte/histórico, não autorização.** Permissões e validações devem ser aplicadas antes de gravar.
4. **MCP é opcional por cliente.** Clientes sem MCP usam API, CLI, pacote exportado ou fluxo manual limitado.
5. **Sem escrita direta pelo modelo.** A IA solicita uma operação; o serviço valida e confirma.
6. **Sem dependência de memória conversacional.** Continuidade vem de registros persistidos e exportáveis.
7. **Falha segura.** Se não houver capacidade ou persistência, o resultado é rascunho, nunca sucesso oficial.

## 5. Fluxo de uma mutação

1. O adaptador identifica o usuário, a escola, o curso e as capacidades disponíveis.
2. O Mestre solicita a operação com parâmetros tipados.
3. O serviço autentica e autoriza o ator e valida o estado atual.
4. O serviço verifica idempotência, versão e concorrência.
5. A política solicita aprovação humana quando necessário.
6. O core aplica as regras e prepara a alteração.
7. A persistência confirma a transação e grava auditoria.
8. O serviço devolve identificador, estado e evidência verificável.
9. O adaptador comunica apenas o resultado recebido.

## 6. Evolução da arquitetura atual

A implementação atual é um monólito local em Python com documentação Markdown, schemas JSON, arquivos de estado, CLI e verificador. A migração deve extrair módulos internos por responsabilidade antes de introduzir servidores remotos. A arquitetura de destino não justifica uma reescrita total.
