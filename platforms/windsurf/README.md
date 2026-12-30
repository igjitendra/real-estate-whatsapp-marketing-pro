# Windsurf (Devin Desktop) adapter

Windsurf's Cascade docs now live at docs.devin.ai ("Devin Desktop"). Checked on 2026-12-30:
- **Agent Skills are supported natively:** a folder with `SKILL.md` (YAML `name` + `description`). Workspace: `.devin/skills/`, `.agents/skills/`, or legacy `.windsurf/skills/`. Global: `~/.config/devin/skills/` or `~/.agents/skills/`. It is used automatically when relevant, or with `/skill-name`.
- **Workflows:** `.devin/workflows/*.md` or legacy `.windsurf/workflows/*.md`, run manually with `/workflow-name`, 12,000 characters max each.
- **Rules:** `.devin/rules/*.md` or legacy `.windsurf/rules/*.md`, frontmatter `trigger: always_on | model_decision | glob | manual`.

## Install (recommended: native skill)
1. Copy everything inside `dist/windsurf/` into your project root:
   - `.windsurf/skills/real-estate-whatsapp-marketing-pro/` (the skill)
   - `.windsurf/workflows/re-*.md` (optional shortcuts: `/re-rewrite`, `/re-template`, `/re-campaign` …)
2. Prefer the new paths? Rename `.windsurf/` to `.devin/`. Or put the skill in `.agents/skills/`, which Codex, Cursor and Antigravity also read.
3. Global use: copy the skill folder to `~/.agents/skills/`.
4. Reload, then ask "Rewrite this property message: …" or type `/real-estate-whatsapp-marketing-pro`.

## Older versions without skills
Use `dist/windsurf/legacy-rule/.windsurf/rules/real-estate-whatsapp-marketing-pro.md` (a `model_decision` rule that points to the skill folder).

Docs: https://docs.devin.ai/desktop/cascade/skills · https://docs.devin.ai/desktop/cascade/workflows
