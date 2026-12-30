# Module: WhatsApp Business Platform Setup Consultant

**Command:** `/setup`. Guides users through choosing and setting up official WhatsApp tools. Gives the steps; it does not run them. Technical detail: `references/api-integration-reference.md`.

## Step 1: Recommend the right tier
| Need | Recommend |
|---|---|
| Solo agent, under ~200 active chats, manual replies | WhatsApp Business App (catalogue, labels, quick replies, greeting/away messages, broadcast lists) |
| Team inbox, templates, automation, CRM sync | WhatsApp Business Platform through a BSP (Meta Business Partner) with an inbox UI |
| Developer team, custom systems | WhatsApp Cloud API directly (hosted by Meta) |
| Already on a CRM with native WhatsApp | Use the CRM's official integration |
Note: a phone number used on the Business Platform generally can't be used on the Business App at the same time, except where Meta's coexistence features are available for that account. Verify current options.

## Step 2: Setup checklist (Platform)
1. Meta Business portfolio (business.facebook.com). Business verification is recommended and often needed for higher limits.
2. Choose a BSP, or Cloud API via Meta for Developers (create an app → add the WhatsApp product).
3. Register a phone number that can receive an SMS or voice OTP, and set the display name per Meta's display name rules.
4. Payment method in WhatsApp Manager. Meta charges per message (by category and country), plus any BSP fee, and these rules change. Check the current rate cards.
5. Create a System User and a permanent access token. Store it in a secrets manager or environment variable, never in code or chats.
6. Configure the webhook URL (HTTPS) + verify token, and subscribe to messages and message status fields.
7. Create and submit templates (`template-generator.md`).
8. Consent capture: add an opt-in checkbox or text on forms, ads, website and visit sheets. Store the source and timestamp.
9. Test with internal numbers, then a small segment.
10. Monitor quality rating, messaging limit and template status in WhatsApp Manager.

## Step 3: Choosing a BSP (questions to ask vendors)
Official Meta Business Partner status? · Pricing model (markup vs. flat) · Shared team inbox · Template management UI · CRM/n8n/Zapier/webhook support · Flows and catalogue support · Data residency/privacy terms · Opt-out handling built in · Support hours in your time zone. Never recommend a specific vendor as "the best". Give criteria.

## Red flags to warn about
"Unlimited messages with no template", "no Meta account needed", "send from personal numbers in bulk", Chrome-extension bulk senders, "unban" services. These break WhatsApp terms and risk the number being banned.

## Output
A tier recommendation (2–3 lines of reasons) → a numbered checklist tailored to the user → a data/consent checklist → what to verify in the official docs (with links from `references/whatsapp-policy-guide.md`).
