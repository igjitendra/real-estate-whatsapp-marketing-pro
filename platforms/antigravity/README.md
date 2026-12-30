# Google Antigravity adapter

Antigravity supports **Agent Skills** (a `SKILL.md` folder, discovered by name and description, loaded on demand) plus **rules** and user-triggered **workflows**.

## Install
- **Workspace skill:** copy `dist/antigravity/.agents/skills/real-estate-whatsapp-marketing-pro/` into your workspace at `.agents/skills/`. Older versions use `.agent/skills/`; Antigravity keeps backward support.
- **Global skill:** copy the same folder to `~/.gemini/antigravity/skills/`.
- **Optional workflows:** copy `dist/antigravity/.agents/workflows/re-*.md` into your workspace workflows folder (`.agents/workflows/`, or `.agent/workflows/` on older versions) to get `/re-rewrite`, `/re-campaign` etc.
- Restart the agent session. Ask "Rewrite this property message…" and the skill should activate automatically.

Note: the docs warn when a SKILL.md body is over about 24 KB. Ours is far smaller, and detail lives in subfolders.
Docs: https://antigravity.google/docs/skills
