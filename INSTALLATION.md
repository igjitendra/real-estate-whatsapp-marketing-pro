# Installation

## 0. Get the packages
Ready-built packages are inside the release ZIP under `real-estate-whatsapp-marketing-pro/dist/`. To rebuild after editing:
```bash
bash scripts/build.sh          # needs bash + zip
python3 scripts/validate.py    # optional consistency check
```

## 1. Claude
| Where | Steps |
|---|---|
| Claude Code (personal) | `cp -R dist/claude/real-estate-whatsapp-marketing-pro ~/.claude/skills/` |
| Claude Code (project) | `cp -R dist/claude/real-estate-whatsapp-marketing-pro <project>/.claude/skills/` |
| Claude.ai / desktop / mobile | Settings → Capabilities (Skills) → Upload skill → the `.zip`. Skills/code execution must be enabled on your plan |
| Claude API / Agent SDK | Upload through the Skills API, or place the folder in `.claude/skills/` for the Agent SDK |
Check: start a new chat and ask "What can the real estate WhatsApp skill do?"

## 2. OpenAI
| Where | Steps |
|---|---|
| Codex | `cp -R dist/openai/codex/real-estate-whatsapp-marketing-pro ~/.codex/skills/` or into `<repo>/.agents/skills/`. Restart Codex |
| ChatGPT Custom GPT | Create GPT → Configure → paste `gpt-instructions.md` into Instructions → upload `knowledge-1/2/3` → Save |
| ChatGPT Project | Paste the instructions into Project instructions, add the knowledge files to the project |
| API / Agents SDK | Use `dist/universal/real-estate-whatsapp-marketing-pro.system-prompt.md` as the system/developer prompt |

## 3. Cursor
Copy the contents of `dist/cursor/` into the project root (`.cursor/rules/…mdc` + the skill folder). Reload. Ask in Agent chat or attach with `@real-estate-whatsapp-marketing-pro`.

## 4. Windsurf
Copy the contents of `dist/windsurf/` into the project root (`.windsurf/rules/`, `.windsurf/workflows/`, skill folder). Reload. Use `/re-rewrite`, `/re-template`, `/re-campaign` … or plain language.

## 5. Google Antigravity
Copy `dist/antigravity/.agents/` into the workspace (skills + workflows), or the skill folder alone to `~/.gemini/antigravity/skills/` for global use. Older versions use `.agent/` instead of `.agents/`.

## 6. Other AI tools
Paste `dist/universal/real-estate-whatsapp-marketing-pro.system-prompt.md` as the system prompt (needs about a 32k+ token context), or `compact-prompt.md` for small-context tools.

## Troubleshooting
| Problem | Fix |
|---|---|
| Skill doesn't trigger | Start a new session. Mention "WhatsApp" + "property", or use a slash command. Check the folder name is exactly `real-estate-whatsapp-marketing-pro` and contains `SKILL.md` |
| Claude upload rejected | Upload the ZIP whose top folder is the skill folder (as built). Don't re-zip the contents loose |
| Codex validation error | The `name`/`description` must stay single-line. Don't edit the frontmatter formatting |
| ChatGPT ignores the rules | Check the full instructions were pasted (about 5.4k characters) and the knowledge files uploaded. Start a new chat |
| Windsurf workflows missing | The files must be in `.windsurf/workflows/` at the workspace root. Reload the window |
| Output too long or cut off | Ask for one section at a time ("only the templates"), or use `/short` |
| Hindi looks odd | Ask "simpler Hindi" or `/hinglish`. Set Languages in `/profile` |
| Wrong currency or units | Set Currency & units in `/profile` |
