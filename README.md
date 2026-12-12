# PAI-MEI — sistema operacional pedagógico independente de IA

> O método, o estado da escola, as avaliações e o histórico pertencem ao PAI-MEI. Modelos e agentes são clientes substituíveis, limitados por capacidades e permissões verificadas.

O PAI-MEI preserva o motor pedagógico v0.4.1 e acrescenta uma arquitetura interoperável em evolução: contratos versionados, descoberta de capacidades, API HTTP, MCP opcional, CLI, adaptadores genéricos, auditoria e pacotes de continuidade.

## Camadas

- **Core:** invariantes pedagógicas, validação e progressão independentes de fornecedor.
- **Contratos:** schemas versionados, envelopes de operação, eventos e continuidade.
- **Serviços:** autorização, idempotência, validação, persistência e auditoria.
- **Adaptadores:** MCP, REST, CLI e integrações específicas; sem autoridade pedagógica própria.
- **Infraestrutura:** armazenamento, Git, execução, backup e agendamento.

## Começar

A norma pedagógica existente continua em motor/ e a CLI histórica em ferramentas/escola.py. A nova interface de serviço pode ser executada com Python 3.10+:

- CLI: python -m cli.pai_mei status
- API local: configure PAI_MEI_TOKENS e execute python -m services.api.server
- MCP opcional: pip install '.[mcp]' e python -m services.mcp.server

Consulte specs/PAI-MEI-SPEC.md, specs/openapi.yaml, docs/integrations/README.md e docs/administration/security.md. A API/MCP atuais são uma base funcional inicial, não uma certificação de prontidão para produção multiusuário.

## Compatibilidade

Uma IA não é simplesmente “compatível”. Deve declarar capacidades como available, unavailable, conditional ou unknown e comprovar o nível P0–P4 por testes. Sem ferramenta ou permissão, deve oferecer alternativa segura e nunca alegar persistência não confirmada.

## Preservação

A implementação nova não altera registros existentes em estado/, avaliações/ ou histórico/, nem substitui a CLI antiga. A migração do motor e a portabilidade completa dos cursos seguem etapas explícitas. Consulte docs/roadmap/implementation-status.md para limites conhecidos.
