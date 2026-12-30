# Platform adapters

One shared core (`SKILL.md` + `core/ modules/ references/ templates/ workflows/`) and thin adapters per platform. Don't edit content here. Edit the core, then run `scripts/build.sh`, which assembles ready-to-install packages in `dist/`.

| Platform | Native mechanism | Adapter folder | Built package |
|---|---|---|---|
| Claude (Claude Code, Claude.ai, Claude API/Agent SDK) | Agent Skills (`SKILL.md` folder) | `claude/` | `dist/claude/` + `.zip` |
| OpenAI Codex | Agent Skills (`SKILL.md` folder) | `openai/` | `dist/openai/codex/` |
| ChatGPT (Custom GPT / Project) | Instructions + knowledge files | `openai/` | `dist/openai/chatgpt/` |
| OpenAI API / Agents SDK | System prompt (+ file search) | `openai/` | `dist/universal/` |
| Cursor | Project rules `.cursor/rules/*.mdc` | `cursor/` | `dist/cursor/` |
| Windsurf | Rules `.windsurf/rules/` + workflows `.windsurf/workflows/` | `windsurf/` | `dist/windsurf/` |
| Google Antigravity | Agent Skills `.agents/skills/` + workflows | `antigravity/` | `dist/antigravity/` |
| Any other LLM / agent | Single-file system prompt or the skill folder | `universal/` | `dist/universal/` |

Formats were checked against public documentation on 2026-12-30. Platforms change, so re-check the links in each adapter README at every release.
