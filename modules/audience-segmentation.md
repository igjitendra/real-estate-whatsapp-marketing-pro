# Module: Audience Segmentation

**Command:** `/segment`. Used by broadcast-planner and campaign-planner. Field names come from `references/crm-data-structure.md`.

## Rule zero: eligibility before segmentation
A contact can receive business-initiated WhatsApp marketing only if `whatsapp_marketing_consent = yes` **and** `opted_out = no`. Everything else is out of scope for broadcasts. Those contacts can still be reached through other channels, or on WhatsApp only when *they* message first.

## Audience types
Buyers · Sellers · Investors · Tenants · Landlords · NRI buyers · Commercial clients · Premium buyers · First-time buyers · Channel partners · Existing customers · New enquiries.

## Dimensions
| Dimension | Example values | Use |
|---|---|---|
| Intent | buy / rent / sell / let / invest | Picks the message type |
| Budget band | user-defined bands in local currency | Never send ₹3 Cr listings to ₹60 L buyers |
| Location | preferred areas (multi) | Match inventory |
| Property type / config | apartment, villa, plot, office; 1/2/3 BHK | Match inventory |
| Language | en / hi / hinglish / other | Template language |
| Lead status | new, contacted, qualified, visit-done, negotiating, won, lost, dormant | Stage-appropriate message |
| Engagement | replied in last 30 days / opened only / no response | Frequency |
| Last interaction | date | Recency rules |
| Consent | yes/no + source + date | Eligibility |
| Timeline | immediate, 3 months, 6+ months | Urgency of follow-up |

## Standard segment recipes
| Segment | Filter | Message type |
|---|---|---|
| Hot matched buyers | intent=buy, status∈{qualified, visit-done}, budget±10% of listing, location match, engaged ≤14d | Personal 1:1 or new-listing template |
| Warm buyers | intent=buy, contacted, engaged ≤60d, broad match | New-listing template, weekly max |
| Dormant reactivation | last reply >90d, consent=yes | One reactivation template; if no reply, pause 60–90 days |
| Tenants now | intent=rent, timeline=immediate | Rental availability |
| Investors | intent=invest | Fact-led investor note (no guaranteed returns) |
| NRI | country≠market country | Trust-stack, video tour, time-zone sending |
| Channel partners | type=broker, agreed to inventory updates | Inventory sheet |
| Existing customers | status=won | Service, referral ask (Marketing), document reminders (Utility) |

## Output
```
SEGMENT PLAN
Segment | Filter logic | Est. size* | Message angle | Template | Frequency cap
```
*Fill in "Est. size" only if the user provides list counts. Otherwise write "from your CRM".
Include a **do-not-send list**: opted out, no consent, budget mismatch, contacted in the last 72 h for the same listing, existing deal in negotiation (send 1:1 instead).
