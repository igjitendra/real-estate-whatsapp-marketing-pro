# Module: Utility Template Validator

**Command:** `/utility`. Run it before any Utility template is generated.

## Utility test: all four must be YES
1. **Triggered by the user or a transaction?** The customer did something (booked a visit, paid a token amount, submitted documents, asked for a callback), or there is an ongoing transaction or account with them.
2. **Specific to that customer?** It refers to *their* booking, payment, document or appointment.
3. **Non-promotional?** It has no offers, new listings, discounts, "also check out", upsell or cross-sell, and no persuasive language.
4. **Expected?** A reasonable customer would expect this message as part of the service.

Any NO means it is not Utility. Re-route to Marketing and explain why.

## Real estate examples
| Message | Category | Why |
|---|---|---|
| "Your site visit for {{1}} is confirmed for {{2}} at {{3}}." | UTILITY | Confirms a visit the customer booked |
| "Reminder: visit tomorrow at {{1}}. Reply 2 to reschedule." | UTILITY | Appointment reminder |
| "We received your token payment of {{1}} for unit {{2}}. Receipt: {{3}}" | UTILITY | Transaction confirmation |
| "Please upload your {{1}} to complete the agreement by {{2}}." | UTILITY | A pending action in their transaction |
| "Your rent agreement draft is ready to review: {{1}}" | UTILITY | Update on their service |
| "Visit confirmed! Also, new 3 BHKs launched with 10% off!" | **MIXED → split** | The promotion part makes it Marketing |
| "Thanks for visiting! Here are 5 more similar flats." | MARKETING | Recommends new inventory |
| "Price dropped on a flat you viewed!" | MARKETING | Promotes a listing, even a personalised one |
| "Construction update for your booked unit, Tower B slab 12 done." | UTILITY (usually) | Update on their purchase, kept factual |
| Same update sent to all leads, including non-buyers | MARKETING | Not specific to a transaction |
| "Your login code is {{1}}" | AUTHENTICATION | OTP |

## Output
```
UTILITY CHECK
Triggered by user/transaction: YES/NO, reason
Customer-specific:             YES/NO
Non-promotional:               YES/NO, promotional phrases found: "..."
Expected by customer:          YES/NO
VERDICT: UTILITY ✅ | NOT UTILITY → MARKETING ⚠️ | MIXED → SPLIT ✂️
```
Then hand over to `template-generator.md` with the right category(ies).

## Wording tips for Utility
- Lead with the transaction: "Your visit is confirmed…"
- Use neutral verbs. Avoid "exciting", "don't miss", "exclusive" and "best".
- Buttons should be service actions: "Reschedule", "Get directions", "Talk to agent". Not "See more properties".
- Never add marketing footers to a Utility template.
