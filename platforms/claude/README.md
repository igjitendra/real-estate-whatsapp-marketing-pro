# Claude adapter

The package root **is** a valid Agent Skill: `SKILL.md` with YAML frontmatter (`name`, `description`) plus supporting files that are loaded on demand. Built copy: `dist/claude/real-estate-whatsapp-marketing-pro/` and `dist/claude/real-estate-whatsapp-marketing-pro.zip`.

## Claude Code
- Personal (all projects): copy the folder to `~/.claude/skills/real-estate-whatsapp-marketing-pro/`
- One project: copy it to `<project>/.claude/skills/real-estate-whatsapp-marketing-pro/`
- Restart Claude Code or start a new session. Check with "What skills do you have?" and try: `/rewrite` + a pasted message.

## Claude apps (claude.ai / desktop / mobile)
Settings → Capabilities (or Skills) → Upload skill → choose `real-estate-whatsapp-marketing-pro.zip`. Code execution / skills must be enabled on your plan. Menu names may differ by version.

## Claude API / Agent SDK
Upload the skill through the Skills API, or place it in the Agent SDK's skills directory (`.claude/skills/`) and enable skills in your options. See Anthropic's current Agent Skills docs.

## Notes
- `name` is lowercase-hyphenated, matches the folder name, and contains no reserved words.
- The SKILL.md body is under 500 lines. Everything else loads only when needed (progressive disclosure).
- No scripts or network access required.

Docs: https://docs.claude.com (Agent Skills) · spec: https://agentskills.io/specification
