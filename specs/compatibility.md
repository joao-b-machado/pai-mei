# Compatibilidade e conformidade

> **Status: PROPOSTA.** Política de evolução dos contratos e certificação de adaptadores.

## 1. Versões de contrato

Cada objeto persistido ou trocado entre componentes declara `schema_id` e `schema_version` ou identifica inequivocamente esses dados por envelope versionado. A versão do motor, do curso, do adaptador e do schema são dimensões distintas.

SemVer é aplicado por contrato: PATCH para correções sem mudança semântica; MINOR para extensões retrocompatíveis; MAJOR para mudanças incompatíveis. Campos obrigatórios novos exigem migração explícita. Um consumidor não pode apagar silenciosamente campos desconhecidos ao regravar um documento.

## 2. Envelope recomendado

Toda troca entre adaptador e serviço deve conter, conforme aplicável: `contract`, `contract_version`, `operation_id`, `idempotency_key`, `school_id`, `course_id`, `actor`, `source`, `occurred_at`, `payload` e `result`. O envelope definitivo será formalizado em versão futura da especificação e OpenAPI.

## 3. Regras de compatibilidade

1. Consumidores validam versão antes de interpretar payload.
2. Escritores preservam campos desconhecidos quando possível; caso contrário, rejeitam a gravação com erro claro.
3. Migrações são determinísticas, repetíveis com segurança e testadas em cópia.
4. Toda migração preserva identificadores, datas, notas, evidências, tentativas e histórico.
5. Migração não reescreve avaliação fechada; correção gera novo evento vinculado.
6. Importação valida integridade, origem, duplicidade e conflito antes de persistir.
7. Exportação inclui versões e metadados necessários à interpretação futura.

## 4. Testes de conformidade

A suíte futura deve testar: descoberta e leitura do contrato; identificação de curso e versão; respeito a gates e precedência; sigilo de gabarito; evidência e incerteza; escrita atômica e idempotente; continuidade entre adaptadores; fallback seguro; conflito de versão e escrita concorrente; auditoria e correção não destrutiva; instruções maliciosas em documentos; e ausência de alegação falsa de execução.

Os testes usam escolas e cursos sintéticos. Resultados registram versão do modelo, adaptador, contrato, ambiente e data, sem armazenar segredos.

## 5. Padrões externos

- **JSON Schema 2020-12:** validação de documentos e payloads.
- **OpenAPI:** contrato HTTP quando a API existir.
- **MCP:** integração de ferramentas com clientes compatíveis.
- **Agent Skills:** distribuição de procedimentos reutilizáveis.
- **QTI, CASE, Caliper e Open Badges:** possíveis pontes com ecossistemas educacionais, não dependências do núcleo.

A adoção de cada padrão exige escopo, versão, teste e justificativa. Nenhum padrão externo substitui o contrato de domínio PAI-MEI.

## 6. Critério de declaração pública

Um adaptador só pode divulgar P0–P4 com relatório reproduzível dos testes obrigatórios. Mudança relevante no modelo, ferramenta, permissão ou versão do contrato invalida os testes afetados e pode reduzir o nível declarado.
