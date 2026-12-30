# Installation

## 0. Get the packages
Download the latest ZIP from [GitHub Releases](https://github.com/igjitendra/real-estate-whatsapp-marketing-pro/releases/latest). Ready-built packages are inside it under `real-estate-whatsapp-marketing-pro/dist/`.

To build from source (after cloning or editing). Needs Python 3.8+ only, and works on Windows, macOS and Linux:
```bash
python3 scripts/build.py       # Windows: py scripts\build.py
python3 scripts/validate.py    # optional consistency check
```

## 1. Claude
| Where | Steps |
|---|---|
| Claude Code (personal) | `cp -R dist/claude/real-estate-whatsapp-marketing-pro ~/.claude/skills/` |
| Claude Code (project) | `cp -R dist/claude/real-estate-whatsapp-marketing-pro <project>/.claude/skills/` |
| Claude.ai / desktop | Customize → Skills → + → Create skill → Upload a skill → the `.zip` (older versions: Settings → Capabilities → Skills). Code execution must be on (Settings → Capabilities). Uploaded skills are private to your account |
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
Cursor loads Agent Skills natively.
- Project: copy `dist/cursor/.cursor/skills/real-estate-whatsapp-marketing-pro/` into `<project>/.cursor/skills/`
- All projects: copy the same folder to `~/.cursor/skills/`
- Restart Cursor. The agent uses it automatically, or type `/` in Agent chat and pick it.
- Older Cursor without skills: copy `dist/cursor/legacy-rule/.cursor/rules/` and the skill folder (at `.cursor/skills/…`) into the project.

## 4. Windsurf (Devin Desktop)
Windsurf loads Agent Skills natively. Copy the contents of `dist/windsurf/` into the project root (`.windsurf/skills/real-estate-whatsapp-marketing-pro/` + optional `.windsurf/workflows/re-*.md`). New path names work too (`.devin/skills/`, `.devin/workflows/`). Global: copy the skill folder to `~/.agents/skills/`. Reload, then ask in plain language, or use `/re-rewrite`, `/re-template` …

**One copy for several tools:** a skill folder in `<project>/.agents/skills/` is read by Codex, Cursor, Antigravity and Windsurf.

## 5. Google Antigravity
Copy `dist/antigravity/.agents/` into the workspace (skills + workflows), or the skill folder alone to `~/.gemini/antigravity/skills/` for global use. Older versions use `.agent/` instead of `.agents/`.

## 6. Other AI tools
| File | Size | Use when |
|---|---|---|
| `real-estate-whatsapp-marketing-pro.system-prompt.md` | ~30k tokens | Large-context models; all features |
| `real-estate-whatsapp-marketing-pro.lite-system-prompt.md` | ~11k tokens | Messages, templates, follow-ups and compliance only |
| `compact-prompt.md` | ~1.5k tokens | Small models or limited prompt boxes; add the knowledge files if retrieval is available |

## Troubleshooting
| Problem | Fix |
|---|---|
| Skill doesn't trigger | Start a new session. Mention "WhatsApp" + "property", or use a slash command. Check the folder name is exactly `real-estate-whatsapp-marketing-pro` and contains `SKILL.md` |
| Claude upload rejected | Upload the ZIP whose top folder is the skill folder (as built). Don't re-zip the contents loose, and keep the folder name unchanged |
| Codex validation error | The `name`/`description` must stay single-line. Don't edit the frontmatter formatting |
| ChatGPT ignores the rules | Check the full instructions were pasted (about 5.6k characters) and the knowledge files uploaded. Start a new chat |
| `python3` not found (Windows) | Install Python from python.org and use `py scripts\build.py` |
| Windsurf workflows missing | The files must be in `.windsurf/workflows/` (or `.devin/workflows/`) at the workspace root. Workflows run only when you type `/name`. Reload the window |
| `/help` opens the app's own help | Use `/re-help` or just type "help". Many apps reserve some `/commands`; you can always describe the task in plain words |
| Answers mention brands, tools or cities you didn't give | The AI app is mixing in your other memories, skills or connectors (seen in testing). Set a `/profile`, or turn off unrelated skills for clean results |
| Output too long or cut off | Ask for one section at a time ("only the templates"), or use `/short` |
| Hindi looks odd | Ask "simpler Hindi" or `/hinglish`. Set Languages in `/profile` |
| Wrong currency or units | Set Currency & units in `/profile` |
