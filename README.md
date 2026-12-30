# Real Estate WhatsApp Marketing Pro

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE) [![Validate](https://github.com/igjitendra/real-estate-whatsapp-marketing-pro/actions/workflows/ci.yml/badge.svg)](https://github.com/igjitendra/real-estate-whatsapp-marketing-pro/actions/workflows/ci.yml)

**Version 1.2.0** · Free and open source (MIT). A modular AI skill that works as a complete WhatsApp marketing department for real estate professionals.

**Download:** get the ready-to-install ZIP from [Releases](https://github.com/igjitendra/real-estate-whatsapp-marketing-pro/releases/latest). No build needed.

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
| 🧾 Flows Designer | WhatsApp Flows (in-chat forms): requirement capture, visit booking, feedback |
| 🔌 Setup Consultant | Business App vs Platform vs Cloud API, setup checklist, BSP questions |
| 🛡️ Compliance Auditor | 12 checks, severity levels, safer phrase replacements |
| 📊 Analytics | Funnel metrics, leak diagnosis, A/B tests, never invented numbers |
| 📚 Template Library | 60 ready patterns: resale, rental, commercial, projects, premium, site visits, enquiries, customer care, investors, NRI, brokers |
| 🌐 Languages | English, Hindi, Hinglish (core) + starter examples in Marathi, Gujarati, Bengali, Tamil, Arabic, and opt-out keywords in all of them |

## Supported platforms
| Platform | How | Native? |
|---|---|---|
| Claude Code, Claude apps, Claude API / Agent SDK | Agent Skill folder / ZIP upload | ✅ native skill |
| OpenAI Codex | Agent Skill folder | ✅ native skill |
| ChatGPT (Custom GPT / Projects) | Instructions + knowledge files | Adapter (no native skill install) |
| OpenAI API / Agents SDK | System prompt (+ file search) | Adapter |
| Cursor | Agent Skill folder in `.cursor/skills/` (rule file for older versions) | ✅ native skill |
| Windsurf (Devin Desktop) | Agent Skill folder in `.windsurf/skills/` + optional `/re-*` workflows | ✅ native skill |
| Google Antigravity | Agent Skill folder + workflows | ✅ native skill |
| Any LLM (Gemini, Llama, Mistral, local models, n8n AI Agent…) | Single-file prompt: full (~30k tokens), lite (~11k) or compact (~1.5k) | Adapter |

## Installation
See **[INSTALLATION.md](INSTALLATION.md)**. In short: download the release ZIP and copy the folder for your platform from `dist/`. To build it yourself: `python3 scripts/build.py` (Windows: `py scripts\build.py`).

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
| `/flow` | WhatsApp Flow (form) design |
| `/setup` | WhatsApp Business Platform / API setup guide |
| `/audit` `/compliance` | Compliance audit |
| `/analytics` | Performance analysis |
| `/profile` | Save your brand details for the session |
| `/re-help` | List commands (`/help` is often taken by the host app) |
Commands are optional. Plain language works too ("make this shorter", "is this allowed?").

## Module structure
```
SKILL.md            entry point + router
core/               identity, rules, input analysis, response standards, quality gate
modules/            17 capability modules
references/         policy, template categories, glossary, frameworks, design, examples, CRM, API
templates/          11 message pattern libraries
workflows/          8 step-by-step workflows
platforms/          adapters for each platform
tests/              test cases, checklists, compliance and regression tests
scripts/            build.py (packages), validate.py (checks), wordcount.py (word stats)
```

## Compatibility notes
- Uses no code, network, API keys or third-party services. It is pure instructions, so it runs anywhere the model can read files or a long prompt.
- Platform file formats were checked against public docs on 2026-12-30. Platforms change, so see each `platforms/*/README.md`.
- Sending messages, submitting templates and API calls happen in **your** WhatsApp setup. The skill writes content and plans; it does not send anything.

## Limitations
See [USER_GUIDE.md § Limitations](USER_GUIDE.md#limitations).

## Professional setup and support
The skill is free. If you'd like help putting it to work, paid services are available:
- **Setup:** install on your AI platform, create your business profile, and adapt the templates to your market
- **WhatsApp Business Platform:** choosing a BSP or Cloud API, template submission, opt-in capture
- **Automation:** n8n / CRM / Google Sheets workflows (enquiry, visit booking, reminders)
- **Team training** and custom modules for your agency

**Contact:**
- 💬 WhatsApp: [+91 63876 17678](https://wa.me/916387617678?text=Hi%2C%20I%20need%20help%20with%20Real%20Estate%20WhatsApp%20Marketing%20Pro)
- 🐞 Bugs and feature requests: [GitHub Issues](https://github.com/igjitendra/real-estate-whatsapp-marketing-pro/issues)

## Contributing
Pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE). Free for personal and commercial use. Version history: [CHANGELOG.md](CHANGELOG.md).
