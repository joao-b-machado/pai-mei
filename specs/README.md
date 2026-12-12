# Especificações PAI-MEI

> **Status: PROPOSTA.** Esta pasta descreve a arquitetura interoperável em discussão. Não substitui as normas de `motor/` nem altera o comportamento da v0.4.1.

## Objetivo

Tornar o PAI-MEI um sistema pedagógico independente de fornecedor de IA. O método, os dados, as avaliações, os critérios de progressão e o histórico pertencem ao PAI-MEI; cada IA é um cliente com capacidades explicitamente declaradas.

## Documentos

- [PAI-MEI-SPEC.md](PAI-MEI-SPEC.md): contrato central, conceitos e invariantes.
- [architecture.md](architecture.md): camadas, responsabilidades e fronteiras.
- [capabilities.md](capabilities.md): descoberta de capacidades e níveis P0–P4.
- [compatibility.md](compatibility.md): compatibilidade, evolução de contratos e conformidade.
- [migration-v0.4.1.md](migration-v0.4.1.md): inventário da base atual e plano incremental.
- [schemas/capability-profile.schema.json](schemas/capability-profile.schema.json): contrato inicial do perfil de capacidades.
- [schemas/course-manifest.schema.json](schemas/course-manifest.schema.json): contrato inicial de pacote de curso.

## Regra de precedência

Até que uma versão futura do motor aprove formalmente estas propostas, a norma vigente continua sendo a documentação da versão publicada do motor. Estes documentos não autorizam, por si só, alterações em escolas existentes, migrações de dados, criação de serviços ou adoção obrigatória de protocolos.

## Linguagem normativa

Quando estes documentos forem aprovados como norma:

- **MUST / DEVE** indica requisito obrigatório.
- **MUST NOT / NÃO DEVE** indica proibição.
- **SHOULD / DEVERIA** indica recomendação forte, com justificativa para exceções.
- **MAY / PODE** indica opção permitida.

Nesta fase, os termos descrevem o contrato proposto e não mudam a v0.4.1.
