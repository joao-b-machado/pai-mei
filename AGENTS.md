# Regras para agentes de IA neste repositório

Repositório público `pai-mei`: o template da escola do Mestre Pai Mei. Não guarda nada de nenhum discípulo. Estas regras valem para qualquer agente que leia este arquivo: Claude Code, Codex, Gemini CLI, Devin ou outro.

- **O que é o quê:** `motor/` (regras de todo curso), `cartucho/` (modelos com `{{...}}`), `ferramentas/` (`escola.py`, `verificar.py`, `mcp_escola.py`, schemas e testes, só com a biblioteca padrão do Python), `.agents/skills/` (skills do Mestre, a fonte; `.claude/skills/` é cópia), `adaptadores/` (como instalar em cada IA). Mapa completo no `README.md`.
- **Versão:** cada versão do motor ganha uma linha no `CHANGELOG.md`, com a compatibilidade (total, com migração ou quebra), e, depois do merge, uma linha no `VERSOES.md` com o commit (motor/versionamento.md, seções 4 e 8.1). Arquivo do motor que muda ganha a versão nova no cabeçalho. Uma versão por sessão de manutenção.
- **Antes do PR:** `python3 ferramentas/verificar.py --base origin/main` e `python3 -m unittest discover -s ferramentas/testes` verdes. Skill mudou: edite em `.agents/skills/` e rode `python3 ferramentas/verificar.py --corrigir-skills`.
- **Nada pessoal:** nenhum nome, dado, curso ou registro de discípulo; exemplos sempre fictícios. Nenhuma senha, token ou chave (motor/seguranca.md).
- **Mudança de regra** só com o "sim" do dono do template, por PR.
- Escreva em português do Brasil. Termos técnicos ficam no original.
