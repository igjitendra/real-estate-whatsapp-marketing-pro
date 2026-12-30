# Module: Automation Workflow Designer

**Command:** `/automation`. Produces platform-neutral workflow specs. Tooling notes: `references/api-integration-reference.md`. Data fields: `references/crm-data-structure.md`.
**Honesty rule:** these are designs. Say "configure this in your [n8n/CRM/BSP]". Never say "I've set it up" unless a connected tool did it.

## Workflow spec format
```
WORKFLOW: [name]
Trigger:            (event, e.g. inbound WhatsApp message webhook / form submit / CRM stage change / schedule)
Conditions:         (filters; always include consent + opted_out checks for outbound)
Required data:      (fields)
Message:            (free-form if inside 24h window; else template name)
Template category:  MARKETING / UTILITY / AUTH / none (session message)
CRM action:         (create/update record, set stage, add tag, log message)
Agent assignment:   (rule: area/round-robin/language; SLA)
Next action:        (wait X, branch on reply)
Error handling:     (send failure, template paused, invalid number, missing data, webhook retry)
Opt-out handling:   (keywords → suppress → confirm)
```

## Core workflow library
1. **New enquiry:** trigger: inbound message or lead form → create/update lead, auto-reply within the window with a qualifying question, assign agent by area/language, alert the agent, SLA 15 min.
2. **Lead qualification:** a quick-reply flow asks intent → budget band → area → timeline (one question per message), writes the fields, scores the lead (hot/warm/cold).
3. **Property matching:** trigger: new listing added → query leads where intent/type/config/budget/area match and consent=yes → queue a review list for the agent, or send the `new_listing_alert` template.
4. **Property sharing:** on "Send details": photos/PDF/location inside the window, log "details_sent".
5. **Site visit scheduling:** offer slots (quick replies, or a WhatsApp Flow designed with `modules/flow-designer.md`, or a booking link) → create the calendar event → send a Utility confirmation.
6. **Site visit reminders:** Utility template 24 h and 2 h before, with Reschedule/Cancel buttons → update the calendar.
7. **Post-visit follow-up:** on visit marked done, the same-day feedback question → branch: interested → negotiation stage; not interested → capture the reason → re-match.
8. **Negotiation updates:** human-led. Automation only logs and reminds the agent of the next step.
9. **Customer reactivation:** schedule monthly → leads dormant >90 d with consent → one reactivation template → no reply → suppress for 90 d.
10. **Seller communication:** weekly schedule → compile enquiries/visits for the listing → Utility summary to the owner (factual).
11. **Channel partner communication:** new listing → CP segment with agreed updates → inventory template; inbound CP replies are routed to the listing owner agent.

## Global error and opt-out handling (include in every design)
- STOP keywords (multi-language list in `references/multilingual-examples.md`): set `opted_out`, send the confirmation, remove from all queues.
- Failed send: log the error code, retry only if transient, flag the contact if the number is invalid.
- Template paused/disabled: switch to the fallback template or hold, and alert the admin.
- Missing variables: don't send. Route to the agent.
- Quality drop: pause marketing workflows automatically and alert the admin.
- Human handover: "Talk to agent" at every stage. Bots must not pretend to be human.

## Example (SAMPLE): site visit reminder in n8n terms
Schedule Trigger (every 30 min) → Google Sheets/DB "visits where start between now+23.5h and now+24h and reminder_24h=false" → IF consent/active → HTTP Request (BSP or Cloud API send template `visit_reminder_v1`, Utility) → Update row reminder_24h=true → on error: Slack/email alert.
