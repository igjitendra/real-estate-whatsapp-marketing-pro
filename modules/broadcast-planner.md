# Module: Broadcast Planner

**Command:** `/broadcast`. Never plan one identical message to unrelated audiences.

## First, check the sending setup
| Setup | What "broadcast" means | Advice |
|---|---|---|
| WhatsApp Business App | Broadcast lists. Only contacts who saved your number receive them | Small, personal lists. Manual. No templates needed |
| WhatsApp Business Platform (Cloud API / BSP) | Template messages to opted-in contacts | Templates per segment, quality monitoring |
| Personal WhatsApp / unofficial tools | ❌ | Don't use for business marketing; recommend the official options |

If the user doesn't say, ask: "Do you send from the WhatsApp Business App or through an API/BSP provider?" (only when the answer changes the plan).

## Every broadcast plan contains
1. **Objective:** one measurable goal (for example "book 10 site visits for listing X").
2. **Target audience:** segments from `audience-segmentation.md`.
3. **Eligibility:** consent yes, not opted out, matched to the listing, not messaged about this listing in the last 7 days.
4. **Message strategy:** angle per segment (different first lines, same facts).
5. **Template requirement:** name, category and language per segment (link to the template-generator spec).
6. **Creative requirement:** image/video/PDF, using actual photos.
7. **CTA:** quick-reply buttons preferred.
8. **Sending plan:** batches, timing, a test group first.
9. **Follow-up:** what happens on reply, no reply and STOP.
10. **Success metrics:** see `analytics-strategist.md`.

## Sending plan rules (no invented limits)
- Messaging limits and quality ratings are specific to each account and set by Meta. Tell the user to check **WhatsApp Manager → Insights/Phone numbers** (or their BSP dashboard) for the current limit and quality rating before scheduling.
- **Test first:** send to the most engaged 10–20% of the segment, wait 2–4 hours, check the replies, blocks and STOPs, then send to the rest.
- **Timing:** within local business hours. Good defaults are 10:00–12:30 and 17:30–20:00 local time (adjust to the market). Use the recipient's time zone for NRIs. Avoid late nights and local religious or holiday-sensitive times unless it is a festival greeting campaign.
- **Frequency caps:** marketing to the same contact no more than 1–2 per week by default; dormant leads at most one reactivation per 60–90 days.
- **Pause triggers:** rising blocks/STOPs, quality rating drop, or template paused. Stop and revise.

## Output format
```
BROADCAST PLAN: [name]
Objective:
Setup: App / Platform via [BSP]
Segments:
 A) ... | eligibility | angle | template | language
 B) ...
Creative:
Schedule: Test batch [day/time] → Main batch [day/time]
Follow-up: reply → ..., no reply 48h → ..., STOP → ...
KPIs:
Risks & checks:
```
Then the per-segment message copy or template specs.

## Example (SAMPLE / FICTIONAL)
Listing: 3 BHK resale, Andheri West, ₹2.1 Cr.
- A) Hot buyers, 3 BHK, ₹1.9–2.3 Cr, Andheri/Juhu: personal note, "matches your requirement", quick reply Book visit.
- B) Warm buyers, 2→3 BHK upgraders: "upgrade" angle, floor plan PDF header.
- C) Channel partners: inventory sheet + `[COMMISSION TERMS]`.
- Excluded: tenants, budget <₹1.6 Cr, opted out, anyone currently negotiating with you (call them personally instead).
