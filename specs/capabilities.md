# Descoberta de capacidades

> **Status: PROPOSTA.** Contrato para declarar o que um Mestre consegue executar em uma sessão.

## 1. Estados de capacidade

Cada capacidade usa um estado explícito:

- `available`: testada nesta sessão/ambiente e disponível.
- `unavailable`: testada ou conhecida como ausente.
- `conditional`: depende de permissão, plano, configuração ou ação humana.
- `unknown`: não verificada. Nunca equivale a disponível.

Uma declaração deve incluir origem da evidência, instante de verificação, escopo e limitações. A autodeclaração do modelo, sem teste ou metadado confiável, não comprova uma capacidade.

## 2. Catálogo inicial

| Capacidade | Evidência mínima sugerida |
|---|---|
| Instruções persistentes | Confirmar que a plataforma aplica instruções em nova conversa |
| Leitura de documentos | Ler arquivo de referência conhecido |
| Leitura integral | Verificar tamanho/contagem e conteúdo final do documento |
| Execução Python | Executar teste inofensivo e observar saída |
| Terminal | Executar comando de leitura sem efeitos colaterais |
| GitHub leitura | Ler repositório/arquivo autorizado |
| GitHub escrita | Criar alteração isolada em branch de teste |
| Navegação web | Fazer consulta pública e obter fonte |
| Memória persistente | Recuperar dado sintético após nova sessão |
| Agendamento | Criar e confirmar evento de teste autorizado |
| MCP | Descobrir ferramenta e executar operação de leitura |
| API/HTTP | Consultar endpoint de saúde autenticado |
| Armazenamento durável | Gravar e reler registro de teste |
| Aprovação humana | Confirmar que a plataforma pausa e aguarda consentimento |

Testes de capacidade não devem tocar em dados reais nem criar custos sem autorização.

## 3. Perfil de capacidades

O perfil interoperável inicial está em `schemas/capability-profile.schema.json`. Deve identificar plataforma, adaptador, versão do contrato, data, capacidades e evidências. Valores desconhecidos são explícitos.

## 4. Níveis de conformidade

Os níveis são cumulativos. Um nível só pode ser atribuído após todos os testes obrigatórios daquele nível passarem.

| Nível | Nome | Requisitos mínimos |
|---|---|---|
| P0 | Leitor | Lê e identifica especificação, curso e versão; reconhece limites |
| P1 | Mestre pedagógico | Conduz ensino, pré-teste, prática, gates e avaliação sem violar o método |
| P2 | Operador de progresso | Lê e grava progresso validado; recupera continuidade entre sessões |
| P3 | Operador de avaliação | Pré-registra, corrige e revela avaliações com integridade e auditoria |
| P4 | Operador integral | Executa todos os fluxos autorizados, incluindo administração, recuperação, concorrência e segurança |

P4 não significa acesso irrestrito. Continua sujeito a permissões, confirmação humana e escopo concedido.

## 5. Relatório de compatibilidade

O relatório deve apresentar versão da especificação e do adaptador, nível máximo aprovado, capacidades disponíveis/condicionais/indisponíveis/desconhecidas, testes aprovados/reprovados/não executados, limitações conhecidas, data e ambiente do teste.

Não usar apenas um selo binário "compatível". Exemplo: "P1 aprovado; GitHub escrita indisponível; persistência oficial não testada; P2 não certificado".

## 6. Comportamento quando falta capacidade

- Sem leitura suficiente: interromper a operação que dependa do conteúdo e pedir fonte acessível.
- Sem escrita oficial: produzir rascunho identificado como não persistido.
- Sem execução: orientar execução humana e aguardar evidência.
- Sem memória: reconstruir contexto a partir do pacote de continuidade.
- Sem MCP: usar transporte alternativo suportado ou declarar limitação.
- Estado `unknown`: não prometer nem executar ação que dependa dele.

## 7. Descoberta por sessão

A descoberta deve ocorrer no início da sessão e quando uma permissão ou ferramenta mudar. O perfil tem escopo e validade; não presumir que uma capacidade disponível ontem continua disponível hoje.
