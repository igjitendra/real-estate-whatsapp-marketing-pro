# User guide

## How it thinks
For every request it (1) works out which job you want, (2) pulls the facts out of what you gave it, (3) asks at most one question if something essential is unclear, otherwise marks gaps as `[PLACEHOLDERS]`, (4) produces copy-ready output, and (5) checks accuracy, language and compliance before answering.

## Everyday tasks
| You want to… | Say |
|---|---|
| Fix a message you got from another broker | `/rewrite` + paste |
| Make a short Status line | `/short` + paste |
| Send in Hindi | `/hindi` + paste |
| Get a Meta-approved-style template | "Template for new listing alerts" |
| Check if something can be Utility | `/utility` + your text |
| Plan who to send a new listing to | `/broadcast` + listing details |
| Get a poster idea | `/creative` + details |
| Script a walkthrough video | `/video` + details |
| Plan messages for leads who went quiet | `/followup` new enquiry, no reply |
| Automate site visit reminders | `/automation` site visit reminders with Google Sheets + n8n |
| Design an in-WhatsApp booking form | `/flow` site visit booking |
| Set up the WhatsApp API | `/setup` |
| Check a message before sending | `/audit` + paste |
| Understand campaign results | `/analytics` + your numbers |
| Everything for one listing | `/all` + details |

## Business profile
Save your brand once per chat with `/profile` (brand, agent, markets, currency/units, registration no., languages, tone, emoji level, signature, opt-out line). On tools with project files (Claude Code, Cursor, Windsurf, Antigravity, Codex), ask it to save the profile as `business-profile.md` so it is reused automatically.

## Key ideas you'll see
- **Opt-in:** only message people who agreed to hear from you on WhatsApp. The skill treats this as required.
- **24-hour window:** after a customer messages you, you can reply freely for 24 hours. After that you need an approved template (on the Business Platform).
- **Marketing vs Utility:** anything promotional is Marketing. Utility is only for confirmations and updates about something the customer already did.
- **Placeholders:** `[PRICE]` means you must fill it in. The skill never guesses facts.

## Limitations
- It writes content and plans. It does **not** send messages, submit templates, call APIs, or access your CRM unless your AI platform has real integrations connected, and even then it acts only through them.
- Meta policies, pricing and messaging limits change. The skill points you to official pages instead of quoting numbers. Always check WhatsApp Manager or your BSP.
- Template approval and categorisation are Meta's decision. No approval is guaranteed.
- AI image and video tools can produce inaccurate visuals. Use them only for illustrative elements and always label them.
- Not legal, tax, financial or regulatory advice. Have local requirements (real estate regulator, privacy, consumer law) checked by a professional.
- Language quality is strongest in English, Hindi and Hinglish. The Marathi, Gujarati, Bengali, Tamil and Arabic examples are AI-written starters: get a native speaker to check them. Other languages depend on the model.
- Output quality depends on the AI model and platform used. Smaller models may skip steps, so use slash commands for more consistent results.
- Analytics are only as good as the data you provide. It won't estimate missing numbers.
