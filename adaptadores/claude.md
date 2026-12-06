# Adaptador: Claude

> **Status: NORMA.** Motor v0.1.2, 06/12/2026. Como instalar e conduzir um curso no Claude. Recursos de produto mudam; confira a documentação do Claude quando algo aqui não bater.

## Onde cada coisa fica

| Peça | No Claude |
|---|---|
| Instruções fixas | "Instruções do projeto" de um Projeto; a cópia oficial do texto fica no documento `curso/instrucoes.md` |
| Motor, cartucho e registros | Documentos do Projeto, com os mesmos caminhos do template (`motor/…`, `curso/…`, `registro/…`, `historico/…`). Todo documento fica numa pasta: um nome solto, sem pasta, o Projeto grava em `claude/` |
| Sessões de estudo | Conversas dentro do Projeto, no site, no app de celular ou no app de desktop |
| Foto, avaliações e código das práticas | Repositório privado do curso no GitHub, acessado numa sessão que tenha o repositório e execução de código |
| Laboratório de prática | Claude Code no computador do discípulo, com o repositório do curso clonado |

## Regras de uso

- **Estudo pelo celular:** funciona para aulas, revisões e /status. Avaliação pré-registrada e foto precisam de uma sessão com execução de código e acesso ao repositório; no celular sem isso, vale o "sem pré-registro" de [motor/capacidades.md](../motor/capacidades.md).
- **Repositório do curso:** um `CLAUDE.md` na raiz diz ao Claude Code as regras locais (o que é foto, onde ficam avaliações, o que nunca entra no repositório). Modelo abaixo.
- **Memória do Claude:** pode ajudar, mas o curso não depende dela. Onde o discípulo parou está nos registros.

## Modelo de CLAUDE.md para o repositório do curso

```markdown
# Regras para o Claude neste repositório

Repositório privado do curso "{{nome}}", conduzido pelo Mestre Pai Mei (template: <link do template>, motor v{{versão}}).

- Não faça o trabalho do discípulo: práticas e projetos são dele. Pistas graduais; código de solução só se ele pedir depois de tentar.
- Gabarito só depois da resposta: avaliações pré-registradas entram em `avaliacoes/` só depois da revelação, num commit só, e não se reescrevem.
- `projeto/` é foto de mão única dos documentos do Projeto. Só o Mestre commita ali; ninguém edita à mão.
- Foto antes de editar qualquer documento do Projeto (motor/versionamento.md, seção 7).
- {{dados proibidos, segredos fora do código, regras de push}}
- Responda em {{idioma}}.
```
