# Cursor adapter

Cursor supports **Agent Skills** natively. It discovers `SKILL.md` folders in `.cursor/skills/` and `~/.cursor/skills/`, and for compatibility also reads `.agents/skills/` and `.claude/skills/`. The agent picks a skill from its description, or you can type `/` in Agent chat and choose it.

## Install
- **Project:** copy `dist/cursor/.cursor/skills/real-estate-whatsapp-marketing-pro/` into `<project>/.cursor/skills/`
- **All projects:** copy the same folder to `~/.cursor/skills/`
- Restart Cursor, then ask: "Rewrite this property message: …"

## Older Cursor versions (no skills)
Copy `dist/cursor/legacy-rule/.cursor/rules/real-estate-whatsapp-marketing-pro.mdc` into `<project>/.cursor/rules/`, and keep the skill folder at `<project>/.cursor/skills/real-estate-whatsapp-marketing-pro/`. The rule is *Agent Requested* (`alwaysApply: false`) and points the agent to the skill files. Attach it manually with `@real-estate-whatsapp-marketing-pro`.

Docs (checked 2026-12-30): https://cursor.com/docs/skills · https://docs.cursor.com/context/rules
