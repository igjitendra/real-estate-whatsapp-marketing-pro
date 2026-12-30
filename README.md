# Real Estate WhatsApp Marketing Pro

**Version 1.0.0** · A modular AI skill that works as a complete WhatsApp marketing department for real estate professionals.

Paste a messy broker forward and get a clean, compliant, ready-to-send message in English, Hindi or Hinglish. Ask for a WhatsApp Business template and get a submission-ready spec in the right category. Describe a listing and get a segmented broadcast plan, poster brief, video script, follow-up sequence and automation design.

> Independent product. Not affiliated with, endorsed by or sponsored by Meta Platforms, Inc. or WhatsApp LLC. "WhatsApp" and "Meta" are trademarks of their respective owners. All other trademarks belong to their owners.

## Features
| Area | What you get |
|---|---|
| ✍️ Smart Message Rewriter | Analyse → clean → restructure → rewrite → word-count stats → quality score. Best, Short, Premium, English, Hindi and Hinglish versions |
| 📏 Shortener | Status-length to compact, keeping every key fact |
| 🏷️ Copywriter | New listing copy from facts, with A/B hooks |
| 📋 Template Engine | Meta template specs (Marketing / Utility / Authentication), variables, samples, buttons, checklist |
| ✅ Utility Validator | A 4-question test that stops Utility misuse, and splits mixed content |
| 📣 Broadcast Planner | Segment-by-segment plans, consent eligibility, test batches, no invented limits |
| 🎯 Segmentation | 12 audience types × 10 dimensions, do-not-send lists |
| 🚀 Campaign Builder | 11 campaign types, full A–L output |
| 🎨 Creative Director | Format choice, briefs, palettes, typography, sizes |
| 🖼️ Image Prompts | Tool-agnostic prompts for illustrative assets, with honesty labels |
| 🎬 Video Director | WhatsApp-length storyboards, VO, captions, shot lists |
| 🔁 Follow-ups | 24-hour-window-aware sequences with exits |
| ⚙️ Automation | 11 workflow specs for CRM, n8n, webhooks, Cloud API and BSPs |
| 🔌 Setup Consultant | Business App vs Platform vs Cloud API, setup checklist, BSP questions |
| 🛡️ Compliance Auditor | 12 checks, severity levels, safer phrase replacements |
| 📊 Analytics | Funnel metrics, leak diagnosis, A/B tests, never invented numbers |
| 📚 Template Library | 60+ ready patterns: resale, rental, commercial, projects, premium, site visits, enquiries, customer care, investors, NRI, brokers |

## Supported platforms
| Platform | How | Native? |
|---|---|---|
| Claude Code, Claude apps, Claude API / Agent SDK | Agent Skill folder / ZIP upload | ✅ native skill |
| OpenAI Codex | Agent Skill folder | ✅ native skill |
| ChatGPT (Custom GPT / Projects) | Instructions + knowledge files | Adapter (no native skill install) |
| OpenAI API / Agents SDK | System prompt (+ file search) | Adapter |
| Cursor | Project rule (`.mdc`) + skill files | Adapter |
| Windsurf | Rule + `/re-*` workflows + skill files | Adapter |
| Google Antigravity | Agent Skill folder + workflows | ✅ native skill |
| Any LLM (Gemini, Llama, Mistral, local models, n8n AI Agent…) | Single-file system prompt | Adapter |

## Installation
See **[INSTALLATION.md](INSTALLATION.md)**. In short: run `bash scripts/build.sh`, then copy the folder for your platform from `dist/`. Ready-built packages ship in the release ZIP.

## Usage examples
```
/rewrite
🔥🔥 2BHK FOR SALE GREEN PARK 950SQFT 85L NEGO CALL NOW!!!
```
```
Create a utility template to confirm site visits customers book on our website.
```
```
/campaign New 3 BHK resale, Andheri West, ₹2.1 Cr, 1,150 sq ft carpet, 14th floor, 3 photos. Audience: buyers + brokers.
```
More in **[EXAMPLES.md](EXAMPLES.md)**.

## Command reference
| Command | Does |
|---|---|
| `/rewrite` | Rewrite a pasted message (multi-version) |
| `/short` | Shorten |
| `/premium` `/english` `/hindi` `/hinglish` | A single version in that tone or language |
| `/copy` | Write new copy from property facts |
| `/template` `/marketing` | Template spec |
| `/utility` | Validate, then make a Utility template |
| `/broadcast` | Broadcast plan |
| `/segment` | Audience segments |
| `/campaign` | Campaign plan |
| `/all` | Full A–L campaign kit |
| `/creative` | Creative brief |
| `/image-prompt` | AI image prompt |
| `/video` | Video plan and script |
| `/followup` | Follow-up sequence |
| `/automation` | Automation workflow spec |
| `/setup` | WhatsApp Business Platform / API setup guide |
| `/audit` `/compliance` | Compliance audit |
| `/analytics` | Performance analysis |
| `/profile` | Save your brand details for the session |
| `/help` | List commands |
Commands are optional. Plain language works too ("make this shorter", "is this allowed?").

## Module structure
```
SKILL.md            entry point + router
core/               identity, rules, input analysis, response standards, quality gate
modules/            16 capability modules
references/         policy, template categories, glossary, frameworks, design, examples, CRM, API
templates/          11 message pattern libraries
workflows/          8 step-by-step workflows
platforms/          adapters for each platform
tests/              test cases, checklists, compliance and regression tests
scripts/            build.sh (packages), validate.py (consistency checks)
```

## Compatibility notes
- Uses no code, network, API keys or third-party services. It is pure instructions, so it runs anywhere the model can read files or a long prompt.
- Platform file formats were checked against public docs on 2026-12-30. Platforms change, so see each `platforms/*/README.md`.
- Sending messages, submitting templates and API calls happen in **your** WhatsApp setup. The skill writes content and plans; it does not send anything.

## Limitations
See [USER_GUIDE.md § Limitations](USER_GUIDE.md#limitations).

## License
Commercial. See [LICENSE](LICENSE). Version history: [CHANGELOG.md](CHANGELOG.md).
