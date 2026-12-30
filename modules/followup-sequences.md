# Module: Follow-up Sequences

**Command:** `/followup`. Per-step timing and message, with category awareness.

## The 24-hour customer service window (key concept)
When a customer messages the business, a customer service window opens (24 h from their last message, per Meta docs). Inside it, the business can send free-form messages. Outside it, the business must use an approved template. Verify current behaviour on Meta's docs. Messages inside the window are not automatically free: Meta's per-message pricing rules change, so check the rate card.
**So:** design follow-ups that invite a reply (a question or quick-reply buttons). Every reply re-opens the window.

## Standard sequences
### A. New enquiry, no reply
| Step | When | Type | Message idea |
|---|---|---|---|
| 1 | Within 5 min | Free-form (inside window) | Thank them, confirm the property, ask 1 qualifying question |
| 2 | +24 h, before window closes | Free-form | Share photos/floor plan, quick replies "Visit / Call / Later" |
| 3 | +3 days | Template (Marketing) | "Still interested in [PROPERTY]? Reply YES for a visit slot" |
| 4 | +10 days | Template (Marketing) | Alternative options matching their needs |
| Stop | No reply after step 4 | n/a | Mark dormant, no more messages for 60–90 days |

### B. After site visit
| Step | When | Message |
|---|---|---|
| 1 | Same day evening | Thank you + "What did you like / what was missing?" (quick replies) |
| 2 | +2 days | Answer their concerns, offer a second visit or the documents |
| 3 | +7 days | Factual update (price/availability change only if true) or alternatives |

### C. Negotiation
Personal 1:1 only, no templates where possible. Keep a factual written record ("As discussed, the owner's revised ask is [AMOUNT]").

### D. Seller/landlord updates
Weekly: enquiries received, visits done, feedback summary, next steps. Utility if it reports on their active listing mandate.

### E. Opt-out
On "STOP", "unsubscribe", "don't message" or "band karo" (any language; keyword list in `references/multilingual-examples.md`): reply once with a confirmation ("Done, you won't get updates from us. Message anytime if you need help."), update the CRM `opted_out = yes`, and suppress from all lists.

## Output
```
FOLLOW-UP SEQUENCE: [scenario]
| Step | Timing | Window/Template | Category | Message | Buttons | Exit condition |
```
Then the full copy of each message in code blocks.

## Example step (SAMPLE)
```
Hi Priya, thanks for asking about the 2 BHK in Green Park.
Is this for your own family or for investment?
```
Buttons/quick replies: "Own use" · "Investment" · "Just browsing"
