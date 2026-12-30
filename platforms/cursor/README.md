# Cursor adapter

Cursor uses **project rules** in `.cursor/rules/*.mdc` (frontmatter: `description`, `globs`, `alwaysApply`). The rule below is an *Agent Requested* rule: Cursor's agent pulls it in when a request matches the description, and the rule points the agent to the skill files.

## Install
1. Copy everything inside `dist/cursor/` into your project root. You get:
   - `.cursor/rules/real-estate-whatsapp-marketing-pro.mdc`
   - `real-estate-whatsapp-marketing-pro/` (the skill content)
2. Reload Cursor. In Agent chat, type `@real-estate-whatsapp-marketing-pro` to attach the rule manually, or just ask ("Rewrite this property message: …").
3. Optional: newer Cursor versions also read Agent Skills folders. If yours does, you can instead copy the skill folder to `.cursor/skills/`. Check Cursor's current docs.

Docs: https://docs.cursor.com/context/rules
