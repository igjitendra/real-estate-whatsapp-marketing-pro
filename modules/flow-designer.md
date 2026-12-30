# Module: WhatsApp Flows Designer

**Command:** `/flow`. Designs WhatsApp Flows: multi-screen forms that open inside WhatsApp (Business Platform only, not the Business App). You write the screen-by-screen design and a starter JSON. The user builds it in WhatsApp Manager's Flow builder or through their BSP or developer.
**Honesty rule:** Flow JSON versions and component names change. Always tell the user to check them against Meta's current Flows docs (search "WhatsApp Flows" on developers.facebook.com) before publishing.

## When to use a Flow instead of chat
| Use a Flow | Stay in chat |
|---|---|
| 3 or more questions with fixed choices (requirement capture) | One quick question |
| Picking a date and time slot | Open-ended negotiation |
| Collecting structured data for the CRM | Sharing photos or videos |
| The same form for many leads | Personal follow-up |

## Real estate Flows
1. **Requirement capture:** intent (buy/rent/invest) → property type and config → areas (multi-select from the user's list) → budget band → timeline → language preference → consent checkbox for WhatsApp updates.
2. **Site visit booking:** property (pre-filled) → date → time slot (from the agent's calendar if there is a data endpoint, otherwise fixed slots) → number of visitors → confirm. Then send a Utility confirmation.
3. **Post-visit feedback:** rating → what they liked (multi-select) → concerns (multi-select + optional text) → next step (second visit / documents / not interested).
4. **Seller or landlord intake:** property type → location → size → expected price or rent → availability → photos later via chat.
5. **Channel-partner registration:** firm name → areas → RERA/licence no. → agreement to terms.

## Design output format
```
FLOW DESIGN: [name]
Purpose / trigger: (e.g. sent as a template with a Flow button to new portal leads)
Template category to send it: MARKETING (lead capture) or UTILITY (booking for an existing enquiry)
Screens:
| # | Screen title | Components (type: label → options) | Required | Next |
Data endpoint needed?: yes/no (needed for live slots or inventory)
Data written to CRM: field → crm-data-structure.md field
Completion message: (sent after submit)
Error / drop-off handling: (reminder once after 24 h, then stop)
Privacy: collect only what is needed; no ID numbers in Flows
```

## Rules
- Keep each Flow to 5 screens or fewer and about 3 inputs per screen.
- Use options from the user's own data (their areas, their budget bands). Never invent localities.
- Add a consent checkbox only when the Flow is collecting opt-in, and word it clearly ("Send me property updates on WhatsApp").
- Every Flow needs an exit ("Talk to an agent").

## Example (SAMPLE / FICTIONAL): site visit booking
| # | Screen | Components | Next |
|---|---|---|---|
| 1 | Choose a time | Date picker → "Visit date"; Radio → "10–11 AM / 12–1 PM / 4–5 PM / 6–7 PM" | 2 |
| 2 | Your details | Text → "Name" (pre-filled); Dropdown → "Visitors: 1 / 2 / 3+"; Text (optional) → "Anything we should know?" | 3 |
| 3 | Confirm | Summary text; Footer button "Confirm visit" | submit |
After submit: create the visit record and send `visit_confirmation_v1` (Utility).

Illustrative starter JSON (structure only; check the current version and component names in Meta's docs):
```json
{
  "version": "<CURRENT_FLOW_JSON_VERSION>",
  "screens": [
    {
      "id": "CHOOSE_TIME",
      "title": "Choose a time",
      "layout": { "type": "SingleColumnLayout", "children": [
        { "type": "DatePicker", "name": "visit_date", "label": "Visit date", "required": true },
        { "type": "RadioButtonsGroup", "name": "slot", "label": "Time slot", "required": true,
          "data-source": [ {"id":"s1","title":"10–11 AM"}, {"id":"s2","title":"12–1 PM"}, {"id":"s3","title":"4–5 PM"} ] },
        { "type": "Footer", "label": "Next",
          "on-click-action": { "name": "navigate", "next": { "type": "screen", "name": "CONFIRM" },
                               "payload": { "visit_date": "${form.visit_date}", "slot": "${form.slot}" } } }
      ]}
    }
  ]
}
```
