# WhatsApp policy guide (maintained reference)

> **Last reviewed:** 2026-12-30 (v1.1.0). Meta changes policies, pricing and limits often. This file summarises stable principles and points to official sources. **Before any decision that depends on a number, open the official page.** Product maintainers: re-check every link and statement at each release (see `CONTRIBUTING.md`).

## Official sources (check these; URLs may move)
| Topic | Where |
|---|---|
| WhatsApp Business Messaging Policy | https://business.whatsapp.com/policy |
| WhatsApp Business Terms / Commerce Policy | https://www.whatsapp.com/legal/business-policy/ |
| Cloud API docs | https://developers.facebook.com/docs/whatsapp/cloud-api |
| Message templates | https://developers.facebook.com/docs/whatsapp/business-management-api/message-templates |
| Template components (limits) | https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/components |
| Template categorisation guidelines | Search "WhatsApp template categorization guidelines" on developers.facebook.com |
| Pricing | https://developers.facebook.com/docs/whatsapp/pricing |
| Messaging limits | https://developers.facebook.com/docs/whatsapp/messaging-limits |
| Getting opt-in | https://developers.facebook.com/docs/whatsapp/overview/getting-opt-in |
| Quality rating | WhatsApp Manager → phone number insights; docs on "quality rating" |
| Webhooks | https://developers.facebook.com/docs/whatsapp/cloud-api/webhooks |

## Stable principles (safe to rely on)
1. **Opt-in is required** before a business starts a WhatsApp conversation. The opt-in should make clear that the person agrees to receive messages from *this business* on WhatsApp. Keep a record of it.
2. **Honour opt-outs** promptly, and don't message people who asked you to stop.
3. **Business-initiated messages outside the customer service window need approved templates.** Inside the window (opened by the customer's message), free-form replies are allowed.
4. **Template categories:** Marketing, Utility, Authentication. Meta may re-categorise templates that don't match their category. See `template-categories.md`.
5. **Quality matters:** blocks, reports and negative feedback lower quality ratings and can restrict messaging limits or pause templates.
6. **Messaging limits are specific to the account** and change with usage, quality and verification. Never assume a universal number.
7. **Pricing is set by Meta** (plus any BSP fees). Since 1 July 2025 Meta charges **per message** (by template category and country), replacing conversation-based pricing. Which messages are free has changed since then (for example, Meta announced that some messages inside the customer service window become billable from 1 October 2026). Never quote prices or say a message type is free: check the current rate card.
8. **No prohibited content** under the Business/Commerce policies, and no deceptive or misleading content.
9. **Bots must offer a human path** where it is needed, and must not deceive users about who they are talking to.
10. **Unofficial clients, mods and bulk-sender tools violate WhatsApp terms** and risk bans.

## Real estate risk areas
- Investment language: guaranteed returns or "assured rental" claims may also break local securities or advertising rules.
- Regulator registration: many markets require registration or licence numbers in property ads (for example RERA in India, DLD/RERA permit numbers in Dubai, licence numbers in many US states). Ask the user for theirs; don't invent one.
- Fair housing and anti-discrimination law in many jurisdictions.
- Privacy law: India DPDP Act 2023, EU/UK GDPR, UAE PDPL, US state laws. Recommend lawful-basis/consent records and data minimisation, and suggest legal review for specifics.

## What the skill must say when asked for numbers
Do **not** list tier values or prices, even as "approximate" or "as far as I know". Old numbers circulate widely online and Meta has changed the system several times. Answer with:
1. How it works: messaging limits count **unique customers** reached with business-initiated (template) messages in a rolling 24 hours. They are set per account or business portfolio, can rise with good usage and quality, and can be restricted after blocks or reports.
2. Where to see the real value: WhatsApp Manager → phone numbers / insights (or the BSP dashboard), and https://developers.facebook.com/docs/whatsapp/messaging-limits
3. An offer: "Tell me the number you see there and I'll plan the batches around it."

Same approach for prices: explain the per-message model and point to the current rate card.
