# Plano técnico de migração da v0.4.1

> **Status: PROPOSTA.** Inventário baseado na árvore e nos arquivos da branch `main` consultados em 12/12/2026. Não é autorização para alterar registros de escolas derivadas.

## 1. Linha de base observada

A v0.4.1 já possui uma base mais estruturada do que um simples conjunto de prompts: motor pedagógico em Markdown; adaptadores documentais; CLI Python (`ferramentas/escola.py`); módulo de estado (`ferramentas/estado.py`); schemas JSON Schema para curso, módulo, nível, avaliação, revisão e registro; verificador e testes automatizados; GitHub Actions, hooks e skills específicas do Claude Code.

O estado oficial dos cursos já é separado da conversa e os registros gerados são protegidos. A migração deve preservar essa propriedade.

## 2. Mapeamento arquivo por arquivo

| Arquivo/pasta atual | Decisão | Destino/ação proposta |
|---|---|---|
| `motor/metodo.md` | Preservar e decompor gradualmente | Fonte das regras pedagógicas; extrair regras testáveis para `core/pedagogy` sem mudar semântica |
| `motor/niveis.md` | Preservar e refatorar | Regras de progressão e domínio em `core/progression` |
| `motor/seguranca.md` | Preservar e ampliar | Política central de segurança e autorização |
| `motor/persona.md` | Preservar | Diretrizes de apresentação do Mestre, fora do core determinístico |
| `motor/comandos.md` | Preservar como referência durante transição | Mapear comandos para operações estáveis |
| `motor/modelos.md` | Preservar e reduzir duplicação | Contratos e schemas passam a ser fonte dos formatos estruturados |
| `motor/capacidades.md` | Refatorar | Apontar para descoberta formal e política de fallback |
| `motor/versionamento.md` | Preservar e ampliar | Governança, migrações, proveniência e compatibilidade |
| `ferramentas/escola.py` | Preservar como CLI/fachada | Encaminhar gradualmente para serviços de aplicação |
| `ferramentas/estado.py` | Refatorar internamente | Separar domínio, persistência e validação sem alterar formatos de saída inicialmente |
| `ferramentas/schemas/*.json` | Preservar; versionar | Acrescentar identificadores e políticas de evolução em migrações explícitas |
| `ferramentas/verificar.py` | Preservar e ampliar | Incorporar validação de contratos, compatibilidade e conformance |
| `ferramentas/testes/*` | Preservar e expandir | Testes de regressão, integração, segurança e conformidade |
| `.github/workflows/verificar.yml` | Preservar e ampliar | CI para lint, schemas, testes e matriz de adaptadores |
| `.githooks/pre-push` | Preservar | Proteção local antes de publicar |
| `.claude/settings.json` | Preservar como integração específica | Não mover regras universais para configurações do Claude |
| `.claude/skills/*` | Preservar e portar | Migrar conteúdo para Agent Skills aberto; manter compatibilidade Claude Code |
| `adaptadores/claude.md` | Preservar como guia do adaptador | Evoluir para implementação/testes Claude |
| `adaptadores/outras-ias.md` | Refatorar | Substituir pressupostos genéricos por contrato e perfil de capacidades |
| `cartucho/*` | Preservar modelos | Tornar curso instalável via manifesto versionado, sem remover compatibilidade |
| `comece-aqui.md` | Preservar e atualizar | Instalação agnóstica, com escolha do adaptador |
| `criar-curso.md` | Preservar e evoluir | Produzir pacote validado pelo manifesto |
| `README.md` | Atualizar após aprovação | Posicionamento como sistema pedagógico independente de IA |
| `CHANGELOG.md`, `VERSOES.md` | Preservar e seguir rigorosamente | Versionar cada mudança de motor e manter commits imutáveis |
| `estado/`, `avaliacoes/`, `historico/` nas escolas | Não reescrever nesta migração documental | Preservar dados existentes; migrações futuras devem ser explícitas e verificadas |

## 3. O que não será feito na primeira etapa

Não reescrever a CLI nem os formatos de estado; não criar API pública ou serviço hospedado; não introduzir servidor MCP antes de estabilizar contratos e autorização; não migrar escolas privadas derivadas; não alterar gabaritos, avaliações fechadas, notas ou histórico; não remover adaptadores e skills atuais; não exigir conta, assinatura ou infraestrutura paga; não declarar compatibilidade sem testes.

## 4. Sequência de implementação

### Etapa A — Especificação e contratos

Aprovar fronteiras de autoridade; versionar schemas de perfil de capacidades, manifesto de curso, operação, erro, evento e continuidade; definir operações e permissões; criar exemplos válidos/inválidos e testes de contrato; definir estratégia de migração/exportação.

**Saída:** contratos revisados e verificáveis; nenhuma mudança de runtime.

### Etapa B — Extração do core e CLI

Separar regras puras da CLI e do acesso a arquivos; criar módulos de domínio; manter `escola.py` como interface compatível; executar testes antigos e novos; provar equivalência com fixtures sintéticas.

**Saída:** core reutilizável sem quebra do fluxo local.

### Etapa C — Serviço e API

Criar camada de serviço sobre o core; adicionar autenticação, autorização, idempotência, transações, auditoria e concorrência; publicar OpenAPI e testes de segurança; começar em ambiente local.

**Saída:** operações remotas verificáveis, sem acesso direto do modelo ao filesystem.

### Etapa D — MCP e adaptadores

Expor ferramentas MCP como fachada fina dos serviços; criar perfil de capacidades por sessão; implementar adaptadores um por vez; oferecer REST/CLI para clientes sem MCP; certificar níveis apenas após testes.

**Saída:** múltiplas IAs operam os mesmos contratos e estado.

### Etapa E — Portabilidade e conformidade

Criar pacotes de curso, exportação/importação e continuidade; portar skills; executar testes de conformidade; publicar matriz de compatibilidade e releases.

**Saída:** troca de IA sem perda de regras ou progresso.

## 5. Critérios de aceitação

- A v0.4.1 continua reproduzível e disponível por commit.
- Testes existentes continuam passando sem alteração semântica.
- Nenhum registro real é migrado sem backup, aprovação e prova de equivalência.
- Cada contrato tem schema, versão, exemplos e testes.
- Adaptadores não contêm regras pedagógicas duplicadas.
- Operações oficiais retornam confirmação verificável.
- Ausência de capacidade resulta em fallback explícito, nunca falsa confirmação.
- PRs de runtime não misturam migração de dados com refatoração de interface.

## 6. Riscos e decisões em aberto

| Tema | Risco | Decisão recomendada |
|---|---|---|
| MCP antes dos contratos | Ferramentas instáveis e acopladas | Contratos primeiro |
| API hospedada | Custo, operação e exposição de dados | Começar local; hospedagem separada |
| Git como banco concorrente | Conflitos e escrita perdida | Serviço transacional para mutações concorrentes |
| Multiusuário | Identidade e isolamento insuficientes | Adiar até existir requisito real |
| Memória de IA | Continuidade inconsistente | Estado oficial externo e exportável |
| Padrões educacionais | Escopo e complexidade prematuros | Integrações opcionais por adaptador |
| Skills abertas | Diferenças entre runtimes | Núcleo de skill agnóstico e testes por adaptador |

## 7. Critério de conclusão desta proposta

Esta PR entrega documentação e contratos iniciais de referência. Ela não conclui as etapas A–E. A implementação só deve começar após revisão dos contratos, dos exemplos e do impacto na compatibilidade das escolas existentes.
