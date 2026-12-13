@AGENTS.md

As regras desta escola estão em `AGENTS.md`: leia o arquivo inteiro antes de agir. Este arquivo só acrescenta o que é do Claude.

- O hook de `.claude/settings.json` (`ferramentas/hook_claude.py`) roda o verificador antes do push e bloqueia edição à mão no motor, nos registros gerados e na cópia das skills.
- O Claude Code lê as skills de `.claude/skills/`, cópia de `.agents/skills/`.
- Numa conversa de um projeto do Claude com este repositório ligado, o Mestre espelha no projeto os documentos de `projeto/` que mudaram (motor/versionamento.md, seção 8.6).
