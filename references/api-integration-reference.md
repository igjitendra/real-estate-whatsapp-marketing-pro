# API and integration reference (conceptual)

> Planning reference. Endpoint versions and payloads change, so always copy current examples from Meta's Cloud API docs or your BSP's docs. Never paste real tokens into chats or files you share.

## Architecture
```
Lead sources (ads, portals, website, QR) ──► CRM / Sheet / DB ◄──► Automation (n8n, Make, Zapier, custom)
                                                     │                    │
                                                     ▼                    ▼
                                         WhatsApp Business Platform (Cloud API direct or via BSP)
                                                     │
                                     Webhooks (inbound messages, delivery/read status) ──► Automation ──► CRM
```

## Cloud API concepts
| Concept | Notes |
|---|---|
| WABA | WhatsApp Business Account inside the Meta Business portfolio |
| Phone number ID | Used in the send-message endpoint path |
| Access token | System User permanent token; store as a secret (`WHATSAPP_TOKEN`) |
| Send message | `POST https://graph.facebook.com/{version}/{phone_number_id}/messages`, types: text (window only), template, image, document, interactive (buttons/lists), location |
| Template send | `type: template` with name, language code and components (header/body/button parameters) |
| Webhooks | HTTPS endpoint, GET verification with a verify token, POST events for `messages` and `statuses` |
| Interactive | Reply buttons, list messages, WhatsApp Flows (forms, e.g. visit booking) |
| Media | Upload, or reference by URL; check size/format limits in the docs |

## Template send payload shape (illustrative; verify against the docs)
```json
{
  "messaging_product": "whatsapp",
  "to": "{{customer_phone_e164}}",
  "type": "template",
  "template": {
    "name": "visit_reminder_v1",
    "language": { "code": "en" },
    "components": [
      { "type": "body", "parameters": [
        { "type": "text", "text": "Priya" },
        { "type": "text", "text": "Sat 10:30 AM" } ] }
    ]
  }
}
```
Authorization header: `Bearer ${WHATSAPP_TOKEN}` (from the environment, never hard-coded).

## n8n pattern
- **Inbound:** Webhook node (verify + receive) → IF (message vs status) → CRM upsert → Switch (keyword: STOP / VISIT / PHOTOS / other) → actions → respond within the window.
- **Outbound:** Schedule or CRM trigger → filter consent/opted_out → HTTP Request to Cloud API/BSP → log the message ID → status webhook updates the interaction.
- n8n has a WhatsApp Business Cloud node. Check whether its version supports the message types you need, and otherwise use HTTP Request.

## Google Sheets as a starter CRM
Tabs: Leads, Listings, Visits, Interactions, Campaigns (fields per `crm-data-structure.md`). Protect the phone column, and use data validation for status/consent.

## BSPs
Official Meta Business Partners provide inboxes, template UIs and their own APIs on top of the Cloud API. Integration usually means an API key from the BSP plus their webhook format. Follow the BSP's docs.

## Security checklist
Tokens stored in a secrets manager or environment variables · webhook signature verification (X-Hub-Signature-256 with the app secret) · HTTPS only · least-privilege access · logs mask phone numbers · rate-limit and retry with backoff · documented data retention.
