# Windsurf adapter

Windsurf (Cascade) uses:
- **Rules** in `.windsurf/rules/*.md` with frontmatter `trigger: always_on | model_decision | glob | manual`. We ship a `model_decision` rule, so the description is always visible and the content loads when relevant.
- **Workflows** in `.windsurf/workflows/*.md`, run with `/workflow-name` in Cascade.

## Install
1. Copy everything inside `dist/windsurf/` into your project root:
   - `.windsurf/rules/real-estate-whatsapp-marketing-pro.md`
   - `.windsurf/workflows/re-*.md` (re-rewrite, re-template, re-campaign …)
   - `real-estate-whatsapp-marketing-pro/` (skill content)
2. Reload Windsurf. Run `/re-rewrite` and paste a message, or just ask in plain language.
3. Global use: add the rule text to Windsurf's global rules instead (Settings → Rules), and keep the skill folder at a fixed path that you reference there.

Rule files have character limits. Ours is short because it points to the skill files rather than inlining them.
Docs: https://docs.windsurf.com (Cascade → Memories & Rules, Workflows). These formats were taken mostly from secondary sources on 2026-12-30. If your Windsurf version supports Agent Skills folders, you can also use the skill folder directly.
