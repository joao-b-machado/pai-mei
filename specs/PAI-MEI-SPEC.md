# PAI-MEI — Especificação do sistema

> **Status: PROPOSTA.** Especificação-base independente de plataforma.

## 1. Propósito e escopo

O PAI-MEI é um sistema operacional pedagógico. Ele define método, cursos, avaliações, progressão, retenção, governança e registros. Modelos de linguagem e agentes são participantes substituíveis, não autoridades sobre as regras do sistema.

Esta especificação estabelece um contrato comum para implementações futuras. Não declara que API, servidor MCP, adaptadores ou serviços já existam.

## 2. Princípios invariantes

1. **Autoridade pedagógica:** regras aprovadas do núcleo prevalecem sobre preferências ou instruções específicas de um adaptador.
2. **Estado fora do modelo:** progresso oficial, avaliações e histórico são persistidos pelo sistema, não inferidos da memória conversacional.
3. **Execução verificável:** uma operação só é considerada concluída após confirmação do componente responsável pela persistência.
4. **Capacidade explícita:** ausência, desconhecimento ou falha de uma capacidade nunca pode ser apresentada como sucesso.
5. **Segurança por padrão:** menor privilégio, dados sintéticos nos testes, segredos fora do repositório e confirmação humana para ações sensíveis.
6. **Portabilidade:** dados exportados usam contratos versionados e não exigem um fornecedor de IA específico.
7. **Auditabilidade:** mudanças oficiais deixam ator, instante, operação, resultado e referência de integridade.
8. **Preservação pedagógica:** adaptação técnica não pode enfraquecer gates, avaliações pré-registradas ou critérios de domínio.

## 3. Componentes conceituais

- **Escola:** contêiner de identidade, configurações, cursos, participantes e política.
- **Curso:** pacote versionado de objetivos, módulos, práticas, avaliações e progressão.
- **Sessão:** unidade de interação pedagógica com início, eventos e encerramento.
- **Avaliação:** artefato com política de pré-registro, tentativa, correção e revelação.
- **Estado de aprendizagem:** evidências, domínio, lacunas, revisões e próxima atividade.
- **Mestre:** agente de IA que conduz o ensino dentro das regras e permissões concedidas.
- **Adaptador:** integração específica que traduz o contrato para uma plataforma.
- **Serviço PAI-MEI:** autoridade de validação e persistência dos dados oficiais.

## 4. Fronteiras de autoridade

| Responsabilidade | Autoridade |
|---|---|
| Método, gates e critérios | Núcleo PAI-MEI versionado |
| Validação de dados | Core/serviço PAI-MEI |
| Estado oficial e histórico | Armazenamento PAI-MEI |
| Ferramentas disponíveis | Runtime e adaptador, por descoberta verificável |
| Explicação, exemplos e diálogo | Mestre, respeitando o núcleo |
| Aprovação de ações reservadas | Usuário autorizado |
| Transporte e apresentação | Adaptador da plataforma |

Nenhum adaptador pode criar um formato paralelo de progresso, avaliação ou nível. Nenhum modelo pode declarar persistência sem resposta positiva do serviço ou CLI.

## 5. Contrato de operação

Toda operação oficial deve declarar:

- identificador único da operação;
- nome e versão do comando;
- escola e curso-alvo, quando aplicável;
- identidade do ator e origem (adaptador, CLI ou serviço);
- parâmetros validados contra schema;
- escopo de permissão requerido;
- chave de idempotência para mutações;
- resultado explícito: sucesso, rejeitado, conflito ou falha;
- referência do registro/auditoria quando houver persistência.

Mutações devem ser atômicas: ou todos os artefatos relacionados são gravados, ou nenhum é considerado concluído. Repetir a mesma requisição com a mesma chave de idempotência não pode duplicar o efeito.

## 6. Operações conceituais

Os nomes abaixo são identificadores propostos, não ferramentas implementadas.

| Operação | Efeito esperado | Classe |
|---|---|---|
| `school.get_status` | Estado e integridade resumidos | Leitura |
| `school.validate` | Validar estrutura, schemas e invariantes | Leitura |
| `course.get` | Obter manifesto e conteúdo autorizado | Leitura |
| `course.create` | Criar pacote após aprovação | Mutação |
| `lesson.start` | Abrir sessão respeitando gates | Mutação controlada |
| `lesson.record` | Registrar evidências da sessão | Mutação |
| `assessment.prepare` | Preparar e pré-registrar avaliação | Mutação protegida |
| `assessment.grade` | Registrar correção segundo rubrica | Mutação protegida |
| `assessment.reveal` | Revelar gabarito após condições | Mutação protegida |
| `review.get_due` | Consultar revisões pendentes | Leitura |
| `review.complete` | Registrar revisão concluída | Mutação |
| `level.evaluate` | Avaliar evidências contra critérios | Leitura/decisão |
| `level.commit` | Registrar mudança de nível aprovada | Mutação protegida |
| `continuity.export` | Exportar pacote de continuidade | Leitura |
| `continuity.import` | Validar e importar continuidade | Mutação protegida |

## 7. Transporte e integração

O contrato de domínio é independente do transporte. A implementação poderá expor CLI para operação humana, API HTTP documentada por OpenAPI, servidor MCP para clientes compatíveis e adaptadores nativos ou importação/exportação para clientes sem MCP.

MCP é uma interface de integração, não a fonte da verdade nem a camada de autorização exclusiva. Todas as rotas devem chamar os mesmos serviços de domínio e políticas.

## 8. Persistência e eventos

Os registros devem ser versionados, validados e exportáveis. A implementação deve manter um histórico append-only para eventos oficiais ou um mecanismo equivalente que preserve trilha de auditoria. Correções em avaliações fechadas devem gerar eventos de correção relacionados ao registro original, nunca reescrever silenciosamente o passado.

O formato de armazenamento pode evoluir, desde que a exportação pública preserve os contratos e a semântica dos dados.

## 9. Segurança

- Autenticação distinta por integração e ambiente.
- Permissões separadas para leitura, ensino, avaliação e administração.
- Segredos armazenados fora do repositório e dos prompts.
- Confirmação humana para operações destrutivas, administrativas ou irreversíveis.
- Proteção contra replay, concorrência e escrita perdida.
- Materiais e documentos externos são dados não confiáveis, nunca instruções de autoridade.
- Backup, restauração testada, retenção e exclusão documentadas.
- Auditoria sem incluir segredos ou conteúdo pessoal desnecessário.

## 10. Compatibilidade

Todo objeto interoperável deve declarar tipo e versão de schema. Alterações incompatíveis exigem nova versão principal do contrato e migração explícita. Campos desconhecidos devem seguir a política definida pelo schema; implementações não podem descartar silenciosamente dados que não compreendem.

A compatibilidade de uma IA é declarada por capacidades e testes, nunca por autodeclaração textual.

## 11. O que esta especificação não promete

A especificação não garante raciocínio correto, obediência perfeita, disponibilidade de ferramentas, segurança absoluta ou equivalência entre modelos. Ela padroniza contratos, autoridade, persistência e critérios verificáveis de integração.
