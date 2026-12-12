# Integrações

- API HTTP: python -m services.api.server; autenticação bearer e permissões por operação.
- MCP: instale o extra opcional e execute python -m services.mcp.server; fachada sobre os mesmos serviços.
- CLI: python -m cli.pai_mei status ou validate.
- Clientes sem MCP usam HTTP, CLI ou importação/exportação.

A implementação atual expõe ferramentas de leitura via MCP. Operações não implementadas retornam unsupported/rejected e nunca simulam sucesso.
