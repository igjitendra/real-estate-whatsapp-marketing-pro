# Template categories: decision guide

## Decision tree
```
Is it a one-time code to verify identity / log in?
 ├─ YES → AUTHENTICATION (Meta preset text only; no promo, no URLs in body)
 └─ NO
     Does ANY part promote, advertise, upsell, cross-sell, re-engage, announce new
     inventory, offer, discount, event invitation, newsletter, greeting with brand promo,
     or encourage a new purchase/visit not already arranged?
      ├─ YES → MARKETING  (even if personalised, even if mixed with a confirmation)
      └─ NO
          Is it triggered by the customer's action or an existing transaction/account,
          specific to them, and expected?
           ├─ YES → UTILITY
           └─ NO  → MARKETING (or redesign)
```

## Real estate mapping
| Use case | Category |
|---|---|
| New listing alert, price drop, project launch, open-house invite, festival greeting, newsletter, "still looking?" reactivation, referral ask, weekly inventory | Marketing |
| Visit booking confirmation, visit reminder/reschedule, payment/token receipt, document request for an ongoing deal, agreement status, possession/handover schedule for a buyer, maintenance ticket update, rent due reminder under an active management contract, seller's listing activity report | Utility |
| Portal or app login OTP, verification of phone for an account | Authentication |
| Visit confirmation + "see other listings" | Mixed: split into Utility + Marketing |
| Construction update sent to all leads | Marketing |
| Construction update to booked buyers about their unit | Utility (keep it factual) |

## Mixed-content handling (required response)
1. Explain: "This template mixes a transactional confirmation with promotion. Meta treats it as Marketing, and Utility submissions with promotion may be re-categorised or rejected."
2. Output **Utility version** (transaction only).
3. Output **Marketing version** (promotion), for opted-in contacts only.

## Notes
- Meta has said it may re-categorise templates automatically when their content doesn't match. Check the current behaviour in Meta's categorisation guidelines.
- Category affects price and delivery rules. Meta charges per message by category and country, and the rules about which messages are free have changed more than once. Check the official pricing page before promising a user anything about cost.
