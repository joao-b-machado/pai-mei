# Adaptador: Claude

> **Status: NORMA.** Motor v0.2.1, 08/12/2026. Como instalar e conduzir a escola no Claude. Recursos de produto mudam; confira a documentação do Claude quando algo aqui não bater.

## Onde cada coisa fica

| Peça | No Claude |
|---|---|
| Instruções fixas | "Instruções do projeto" de um Projeto: o roteador da escola. A cópia oficial do texto fica no documento `escola/instrucoes.md` |
| Motor, escola e cursos | Documentos do Projeto, com os caminhos do template (`motor/…`, `escola/…`, `cursos/<slug>/curso/…`, `cursos/<slug>/registro/…`; o histórico de cada curso fica só no repositório). Todo documento fica numa pasta: um nome solto, sem pasta, o Projeto grava em `claude/` |
| Sessões de estudo | Conversas dentro do Projeto, no site, no app de celular ou no app de desktop. Cada conversa trabalha com um curso (`/curso <slug>`) |
| Foto, avaliações e código das práticas | Repositório privado da escola no GitHub, acessado numa sessão que tenha o repositório e execução de código |
| Laboratório de prática | Claude Code no computador do discípulo (ou nas sessões na nuvem), com o repositório de laboratório do curso |

## Colar as instruções

1. Peça ao Mestre o arquivo `instrucoes-do-projeto.txt`. Ele vem pronto, sem as linhas de cabeçalho. Opcional: copie direto do documento `escola/instrucoes.md` do Projeto, a partir do título, sem as duas linhas de cabeçalho.
2. Abra a página do Projeto (claude.ai/projects → o projeto da escola).
3. Clique em **Set project instructions** (ou no bloco de instruções, se já houver texto).
4. Apague o texto antigo inteiro, cole o novo e clique em **Save instructions**.
5. Abra uma conversa nova no Projeto. O Mestre confere se é o roteador e valida seção a seção.

Só o roteador vai nesse campo. As regras de cada curso ficam como documento, em `cursos/<slug>/curso/instrucoes.md`. Guia oficial: [Como criar e gerenciar projetos](https://support.claude.com/en/articles/9519177).

## Regras de uso

- **Vários cursos no mesmo Projeto:** com muitos documentos, o Projeto passa a buscar trechos em vez de ler tudo (modo RAG do Projeto). Por isso o roteador manda buscar sempre pelo caminho completo do curso ativo e descartar trecho de outro curso. Documentos com nomes claros e caminhos completos ajudam a busca.
- **Estudo pelo celular:** funciona para aulas, revisões e /status. Avaliação pré-registrada e foto precisam de uma sessão com execução de código e acesso ao repositório; no celular sem isso, vale o "sem pré-registro" de [motor/capacidades.md](../motor/capacidades.md).
- **Repositório da escola:** um `CLAUDE.md` na raiz diz ao Claude Code as regras locais. Modelo abaixo.
- **Conectar o GitHub:** passo a passo no [README](../README.md#conectar-o-github-ao-mestre).
- **Memória do Claude:** pode ajudar, mas a escola não depende dela. Onde o discípulo parou está nos registros de cada curso.

## Modelo de CLAUDE.md para o repositório da escola

```markdown
# Regras para o Claude neste repositório

Repositório privado `templo-de-treinamento-lotus-branco`, a escola do Mestre Pai Mei de {{nome do discípulo ou apelido}} (template: <link do template>, motor v{{versão}}). Cursos em `projeto/cursos/<slug>/`; avaliações em `avaliacoes/<slug>/`.

- Não faça o trabalho do objetivo pelo discípulo: pistas graduais; código de solução só se ele pedir depois de tentar. No modo iniciante, o andaime (ambiente, scripts, prova de conceito) é seu, comentado.
- Gabarito só depois da resposta: avaliações pré-registradas entram em `avaliacoes/` só depois da revelação, num commit só, e não se reescrevem.
- `projeto/` é foto de mão única dos documentos do Projeto. Só o Mestre commita ali; ninguém edita à mão.
- Foto antes de editar qualquer documento do Projeto (motor/versionamento.md, seção 8).
- Segurança (motor/seguranca.md): nada de dados ou máquinas do trabalho; nada de dados pessoais reais; nenhuma senha, token ou chave em código, documento, commit ou chat, mesmo neste repositório privado.
- {{regras próprias da escola ou de um curso}}
- Responda em {{idioma}}.
```
