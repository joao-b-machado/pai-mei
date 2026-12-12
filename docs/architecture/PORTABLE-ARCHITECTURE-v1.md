# Especificação de migração — PAI-MEI: arquitetura portátil v1

**Status:** proposta técnica aprovada para elaboração  
**Base:** v0.4.1 (branch main, commit de referência 10ac2de05b1ba79c17e8982cbf2730b500ba1e6e)  
**Destino desta etapa:** documentação de arquitetura; nenhuma migração funcional nesta entrega.

## 1. Objetivo

Evoluir o PAI-MEI de um template de escola conduzida por IA para um sistema operacional pedagógico independente de fornecedor. O método, os dados, as avaliações, o histórico e as regras de integridade pertencem ao PAI-MEI. Modelos e plataformas são adaptadores substituíveis.

“Compatível com qualquer IA” significa interoperabilidade por contratos e níveis de capacidade verificáveis — não garantia de comportamento idêntico de todos os modelos.

## 2. Princípios arquiteturais

1. **Core independente:** regras de domínio e transições de estado não dependem de ChatGPT, Claude, Gemini ou outro modelo.
2. **Contratos explícitos:** entradas, saídas, erros e eventos têm schemas versionados.
3. **Capacidade declarada:** cada integração informa o que consegue fazer; ausência de capacidade nunca é simulada.
4. **Estado persistente canônico:** o repositório/serviço de dados é a fonte oficial; memória conversacional é apenas contexto auxiliar.
5. **Segurança por padrão:** menor privilégio, validação, auditoria, confirmação humana para ações sensíveis e proteção de segredos.
6. **Compatibilidade progressiva:** adaptadores implementam um perfil mínimo e anunciam extensões suportadas.
7. **Migração incremental:** preservar o formato e os fluxos atuais até haver equivalência testada.

## 3. Arquitetura-alvo

```text
IA / Agente (ChatGPT, Claude, Gemini, local, futuro)
                  |
          Adaptador da plataforma
                  |
       Protocolo de integração (MCP / REST)
                  |
       Aplicação / casos de uso PAI-MEI
                  |
             Core pedagógico
          /        |         \
     Avaliação   Progresso   Cursos
          \        |         /
             Portas de domínio
                  |
       Persistência + auditoria
                  |
       Arquivos / Git / banco de dados
```

A CLI atual permanece como interface local. MCP é uma interface de ferramentas para agentes; REST/OpenAPI atende integrações e clientes convencionais. Nenhuma dessas interfaces contém a lógica pedagógica central.

## 4. Mapa de migração por arquivo

### 4.1 Preservar como fonte normativa, com revisão editorial

| Arquivo atual | Destino |
|---|---|
| `motor/persona.md` | Manter como perfil conversacional do mentor, separado das regras executáveis. |
| `motor/metodo.md` | Manter como norma pedagógica; extrair decisões operacionais para casos de uso testáveis. |
| `motor/comandos.md` | Converter comandos em catálogo de operações e exemplos de interface. |
| `motor/niveis.md` | Manter critérios; formalizar evidências e transições no domínio. |
| `motor/seguranca.md` | Expandir para política de segurança e modelo de ameaças. |
| `motor/capacidades.md` | Transformar em matriz formal de capacidades e procedimento de descoberta. |
| `motor/versionamento.md` | Alinhar com SemVer, migrações de dados e compatibilidade de schemas. |
| `cartucho/escola/*` | Preservar como configuração da escola e perfil do estudante, com dados pessoais minimizados. |
| `cartucho/curso/*` | Preservar como conteúdo pedagógico portável; validar por schema. |
| `adaptadores/*` | Reorganizar como adaptadores de plataforma, mantendo guias existentes durante a transição. |

### 4.2 Refatorar sem quebrar compatibilidade

| Arquivo atual | Mudança planejada |
|---|---|
| `ferramentas/escola.py` | Separar CLI de casos de uso; CLI passa a chamar a camada de aplicação. |
| `ferramentas/estado.py` | Isolar repositório de estado e validação; introduzir interface de persistência. |
| `ferramentas/verificar.py` | Reaproveitar verificações como validadores de domínio e comandos de CI. |
| `ferramentas/hook_claude.py` | Manter apenas como integração opcional da Claude; nunca requisito do core. |
| `ferramentas/schemas/*.json` | Versionar e mover para `schemas/`; preservar schemas legados durante migração. |
| `ferramentas/testes/test_escola.py` | Separar testes unitários, integração, segurança, migração e conformidade. |
| `.claude/skills/*` | Preservar como pacote de skills específico da Claude e criar documentação equivalente neutra. |
| `.github/workflows/verificar.yml` | Expandir CI para lint, testes, validação de schemas, segurança e compatibilidade. |
| `comece-aqui.md`, `criar-curso.md` | Atualizar onboarding para instalação por CLI, API ou integração de agente. |

### 4.3 Novos componentes propostos

| Caminho | Responsabilidade |
|---|---|
| `specs/PAI-MEI-SPEC.md` | Especificação normativa do protocolo, entidades e semântica. |
| `specs/compatibility-levels.md` | Perfis P0–P4 e critérios de aprovação. |
| `specs/threat-model.md` | Ativos, ameaças, fronteiras de confiança e mitigação. |
| `core/` | Entidades, regras e serviços de domínio independentes de I/O. |
| `application/` | Casos de uso e orquestração. |
| `ports/` | Interfaces para armazenamento, relógio, identidade, eventos e integrações. |
| `adapters/mcp/` | Servidor MCP com ferramentas e recursos permitidos. |
| `adapters/rest/` | API HTTP descrita por OpenAPI. |
| `adapters/platforms/` | Instruções e adaptadores para ChatGPT, Claude, Gemini e agentes locais. |
| `schemas/v1/` | JSON Schemas canônicos versionados. |
| `migrations/` | Conversores explícitos entre formatos de estado. |
| `tests/conformance/` | Casos de teste comuns a qualquer adaptador. |
| `docs/architecture/` | ADRs, diagramas e decisões arquiteturais. |

A estrutura é alvo conceitual; os diretórios serão criados apenas quando cada etapa tiver implementação e testes correspondentes.

## 5. Contratos de dados

Adotar JSON Schema Draft 2020-12 como base de validação. Toda entidade persistida deve ter, conforme aplicável:

- `schema_version`: versão do contrato do documento;
- `id`: identificador estável, não derivado do nome ou posição;
- `created_at` e `updated_at`: timestamps ISO 8601 UTC;
- `school_id`, `course_id`, `module_id`: referências estáveis quando aplicáveis;
- `status`: enumeração documentada;
- `provenance`: origem, agente/ator e operação que produziu o dado;
- `metadata`: extensão controlada, sem permitir sobrescrever campos normativos.

Regras:
- schemas publicados são imutáveis dentro da mesma versão major;
- mudanças incompatíveis exigem nova versão major e migração;
- campos desconhecidos devem seguir política explícita por contrato (rejeitar ou preservar), nunca comportamento acidental;
- datas e identificadores são normalizados;
- dados pessoais não necessários não são coletados.

## 6. Descoberta de capacidades

Cada adaptador deve declarar capacidades como:

- ler documentos e recursos;
- gravar arquivos ou estado;
- executar código/CLI;
- chamar API;
- usar MCP;
- consultar web;
- armazenar memória persistente;
- agendar tarefas;
- solicitar confirmação humana;
- fornecer identidade/autenticação verificável.

Cada capacidade terá estado: `available`, `unavailable`, `restricted` ou `unknown`, com evidência e escopo. A IA deve distinguir:
- instrução compreendida;
- ação tentada;
- ação executada;
- resultado confirmado.

Não declarar sincronização, commit, avaliação pré-registrada ou agendamento sem confirmação observável da ferramenta correspondente.

## 7. Níveis de compatibilidade

| Nível | Requisito mínimo |
|---|---|
| P0 — Leitor | Lê e explica a especificação, identifica versão e limitações. |
| P1 — Tutor | Conduz ensino conforme método e critérios pedagógicos. |
| P2 — Registrador | Lê e grava progresso por interface suportada, validando schemas. |
| P3 — Avaliador íntegro | Executa avaliação pré-registrada, hash, trilha auditável e regras de correção. |
| P4 — Operador | Administra escola, cursos, revisões, migrações, permissões e auditoria. |

Um adaptador só anuncia um nível depois de passar os testes de conformidade desse nível. Capacidades não disponíveis devem ser explicitamente reportadas.

## 8. Avaliações e integridade

Avaliação oficial exige:
1. instrumento, critérios e gabarito/rubrica definidos antes da aplicação;
2. serialização canônica e hash criptográfico do artefato;
3. registro persistente e timestamp anterior à primeira pergunta;
4. identificação do avaliador e da versão da rubrica;
5. respostas preservadas com trilha de alterações;
6. correção reproduzível e justificativas ligadas aos critérios;
7. verificação do hash e registro de qualquer divergência.

Se o ambiente não puder persistir o pré-registro, a sessão pode ser formativa, mas não deve ser rotulada como avaliação oficial pré-registrada.

## 9. Segurança e governança

- autenticação por mecanismo oficial da plataforma; segredos fora do repositório;
- autorização por papéis e escopos, com menor privilégio;
- confirmação humana para exclusões, publicação, mudanças de nível e operações irreversíveis;
- logs de auditoria sem conteúdo sensível desnecessário;
- operações de escrita idempotentes quando possível;
- proteção contra concorrência e sobrescrita de estado;
- backups e procedimento de restauração testado;
- validação de entradas e arquivos importados;
- conteúdo de cursos/documentos é dado não confiável, nunca instrução de sistema;
- política de retenção, exportação e exclusão de dados;
- dependências fixadas e verificadas; análise automatizada de vulnerabilidades.

## 10. Padrões e interoperabilidade

Obrigatórios para o núcleo:
- JSON Schema 2020-12 para contratos;
- OpenAPI para API HTTP;
- MCP para integração de agentes quando suportado;
- SemVer para releases;
- Agent Skills como formato de distribuição de instruções operacionais quando aplicável;
- testes automatizados de contrato e conformidade.

Opcionais, conforme mercado-alvo:
- 1EdTech QTI para intercâmbio de itens e avaliações;
- CASE para competências e frameworks;
- Caliper Analytics para eventos de aprendizagem;
- Open Badges para credenciais;
- LTI para integração institucional com ambientes de aprendizagem.

Esses padrões opcionais não devem ser adotados por marketing: cada um exige caso de uso, mapeamento semântico e testes de interoperabilidade.

## 11. Plano de execução por fases

### Fase 0 — Especificação e inventário
- aprovar este documento;
- publicar glossário, ADRs e matriz de compatibilidade;
- congelar exemplos de referência v0.4.1;
- definir política de versões e migração.

**Aceite:** especificação revisada, sem ambiguidades críticas e com exemplos válidos.

### Fase 1 — Contratos e compatibilidade retroativa
- criar schemas versionados;
- mapear estado atual para os novos contratos;
- implementar validadores e fixtures;
- testar importação/exportação sem perda.

**Aceite:** todos os dados de exemplo legados migram e podem ser reexportados com equivalência documentada.

### Fase 2 — Core e CLI
- extrair domínio e casos de uso de `escola.py`;
- manter CLI atual como fachada;
- definir portas e persistência;
- cobrir regras pedagógicas com testes unitários.

**Aceite:** CLI mantém comportamento documentado e core roda sem dependência de provedor de IA.

### Fase 3 — API e MCP
- publicar OpenAPI;
- implementar ferramentas MCP mínimas;
- aplicar autenticação, autorização e auditoria;
- adicionar testes de contrato e idempotência.

**Aceite:** cliente externo consegue consultar e registrar uma sessão de teste com permissões mínimas.

### Fase 4 — Adaptadores e portabilidade
- criar adaptadores de referência;
- implementar descoberta de capacidades;
- criar pacote de continuidade/exportação da escola;
- executar suíte P0–P4 por adaptador.

**Aceite:** ao menos dois adaptadores independentes passam no mesmo conjunto de testes aplicável.

### Fase 5 — Operação e releases
- CI completo, análise de dependências e segurança;
- documentação de instalação e atualização;
- release versionada, notas de migração e rollback;
- piloto longitudinal com métricas de aprendizagem e confiabilidade.

**Aceite:** instalação reproduzível, restauração testada, migração documentada e resultados do piloto publicados sem dados pessoais.

## 12. Métricas de qualidade

- taxa de aprovação dos testes de conformidade por adaptador;
- integridade de importação/exportação;
- falhas de validação por schema;
- operações de escrita sem auditoria (meta: zero);
- divergências de estado entre interfaces;
- tempo de recuperação de backup;
- proporção de avaliações oficiais com pré-registro verificável;
- evidência de retenção e transferência de aprendizagem no piloto.

## 13. Fora do escopo da primeira migração

- treinar ou hospedar modelos de linguagem;
- prometer equivalência cognitiva entre modelos;
- construir LMS completo ou marketplace;
- emitir credenciais institucionais sem governança;
- substituir imediatamente todos os arquivos Markdown;
- migrar a escola pessoal privada sem plano e validação próprios.

## 14. Critério de conclusão

A migração só será considerada concluída quando o core for independente de fornecedor, os contratos forem versionados, os adaptadores anunciarem capacidades reais, os testes de conformidade forem executáveis e o estado pedagógico puder ser exportado e restaurado sem depender de uma conversa específica.

**Regra central:** a IA pode mudar; a escola, suas evidências e sua história continuam pertencendo ao discípulo.
