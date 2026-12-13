@AGENTS.md

As regras deste repositório estão em `AGENTS.md`: leia o arquivo inteiro antes de agir. Este arquivo só acrescenta o que é do Claude.

- O hook de `.claude/settings.json` (`ferramentas/hook_claude.py`) roda o verificador antes do push e bloqueia edição à mão na cópia das skills.
- O Claude Code lê as skills de `.claude/skills/`, cópia de `.agents/skills/`.
