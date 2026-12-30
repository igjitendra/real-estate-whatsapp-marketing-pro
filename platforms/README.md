# Platform adapters

One shared core (`SKILL.md` + `core/ modules/ references/ templates/ workflows/`) and thin adapters per platform. Don't edit content here. Edit the core, then run `python3 scripts/build.py`, which assembles ready-to-install packages in `dist/`.

| Platform | Native mechanism | Adapter folder | Built package |
|---|---|---|---|
| Claude (Claude Code, Claude.ai, Claude API/Agent SDK) | Agent Skills (`SKILL.md` folder) | `claude/` | `dist/claude/` + `.zip` |
| OpenAI Codex | Agent Skills (`SKILL.md` folder) | `openai/` | `dist/openai/codex/` |
| ChatGPT (Custom GPT / Project) | Instructions + knowledge files | `openai/` | `dist/openai/chatgpt/` |
| OpenAI API / Agents SDK | System prompt (+ file search) | `openai/` | `dist/universal/` |
| Cursor | Agent Skills `.cursor/skills/` (+ legacy `.mdc` rule) | `cursor/` | `dist/cursor/` |
| Windsurf (Devin Desktop) | Agent Skills `.windsurf/skills/` / `.devin/skills/` / `.agents/skills/` + workflows | `windsurf/` | `dist/windsurf/` |
| Google Antigravity | Agent Skills `.agents/skills/` + workflows | `antigravity/` | `dist/antigravity/` |
| Any other LLM / agent | Single-file prompt (full / lite / compact) or the skill folder | `universal/` | `dist/universal/` |

Formats were checked against public documentation on 2026-12-30: official docs for Claude, Codex, Cursor, Antigravity and Windsurf (now docs.devin.ai). Tip: `.agents/skills/` is read by Codex, Cursor, Antigravity and Windsurf, so one copy there covers all four. Platforms change, so re-check the links in each adapter README at every release.
