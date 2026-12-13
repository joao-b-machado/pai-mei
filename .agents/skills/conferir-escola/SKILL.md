---
name: conferir-escola
description: Conferência de início de sessão da escola do Mestre Pai Mei. Use no começo de toda sessão (estudo ou manutenção), antes de qualquer aula ou mudança.
---

# Conferir a escola

1. `python3 ferramentas/escola.py conferir`: versão do motor (fonte única), verificador, estado do espelho, mapa e "parou em" de cada curso, revisões vencidas e avaliações abertas.
2. Complete o que o script não vê: as instruções coladas no projeto (roteador) e um `cursos/<slug>/registro/rascunho.md` pendente no projeto. O script já lista os rascunhos de outra IA guardados em `rascunhos/` no repositório. Rascunho pendente se aplica antes de tudo (skill registrar-sessao).
3. Verificador vermelho: avise numa linha e corrija antes de gravar qualquer coisa nova. A aula segue.
4. Base `pendente-projeto`: espelhe no projeto os documentos de `projeto/` cujo hash difere da base (`motor/versionamento.md`, seção 8.6).

Tudo certo, a conferência não gera mensagem para o discípulo.
