# Status de implementação da arquitetura universal

Esta entrega implementa partes executáveis da proposta, mas não declara o roadmap inteiro concluído.

## Implementado

- Core inicial de contratos e descoberta de capacidades, com unknown como padrão.
- Schemas versionados para envelope de operação, auditoria e continuidade.
- Serviço de aplicação compartilhado por CLI, HTTP e MCP.
- API HTTP local com bearer tokens e papéis read/teach/admin.
- Servidor MCP opcional com ferramentas de leitura.
- Gravação atômica de arquivos, auditoria append-only e idempotência básica para operações suportadas.
- Operações iniciais: status, validação estrutural, leitura de curso, revisões pendentes/conclusão, registro de sessão e importação/exportação inicial de continuidade.
- Adaptador genérico, Agent Skills portáveis e testes de conformidade iniciais.

## Ainda não certificado / não implementado

- Extração integral das regras de motor/ para core determinístico: exige equivalência formal com v0.4.1.
- API completa do catálogo. course.create permanece bloqueado; avaliação pré-registro/grade/revelação ainda depende da CLI e do motor históricos.
- OAuth por integração, rotação/hash de tokens, rate limiting e TLS terminador para produção.
- Transações multi-processo/distribuídas, controle de revisão otimista e locks distribuídos.
- Backup automático, restauração point-in-time, retenção/expurgo e exclusão auditável.
- Importação/exportação completa dos registros reais de estado/ e avaliações/ com prova de equivalência.
- Adaptadores runtime específicos para ChatGPT, Claude, Gemini e modelos locais.
- Suíte P0–P4 executada contra modelos reais, relatórios assinados e matriz pública.
- QTI, CASE, Caliper, Open Badges e LTI; permanecem extensões opcionais.

## Segurança operacional

O serviço deve permanecer local (127.0.0.1) por padrão. O armazenamento JSON usa lock apenas dentro de um processo; não execute múltiplas instâncias no mesmo diretório. A auditoria registra hash do payload, não o conteúdo. Para produção multiusuário, migre para banco transacional e autenticação robusta antes de expor a rede.

## Compatibilidade e migração

Nenhum registro de escola derivada, gabarito ou avaliação fechada é migrado. A CLI histórica ferramentas/escola.py e os schemas existentes permanecem preservados. A estrutura nova é aditiva e coexistente com a v0.4.1.
