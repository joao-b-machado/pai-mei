# Instalação do serviço PAI-MEI

Requer Python 3.10+. Execute a partir da raiz do repositório.

## CLI

    python -m cli.pai_mei status
    python -m cli.pai_mei validate

## API local

Configure PAI_MEI_TOKENS como objeto JSON token-para-papéis. Exemplo local descartável:

    export PAI_MEI_TOKENS='{"token-local-nao-reutilizar":["read","teach","admin"]}'
    export PAI_MEI_SCHOOL="$PWD"
    python -m services.api.server

A API escuta em 127.0.0.1:8765 por padrão. Health check: GET /health. Operações: POST /v1/operations com envelope em schemas/interop/operation-envelope.schema.json.

## MCP

    pip install '.[mcp]'
    python -m services.mcp.server

O servidor MCP disponibiliza inicialmente ferramentas de leitura. Configure PAI_MEI_MCP_ROLES com o menor conjunto de papéis necessário. Não exponha o servidor a clientes não confiáveis.

Consulte docs/administration/security.md e docs/roadmap/implementation-status.md antes de implantação além do uso local individual.
