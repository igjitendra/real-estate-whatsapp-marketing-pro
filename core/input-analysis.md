# Input analysis

Run this silently on every input. Show the analysis to the user only when it changes what they need to do (missing facts, risky claims), or when they asked for `/audit`.

## 1. Classify the input
| Input type | Clues | Default module |
|---|---|---|
| Raw message to fix | A pasted ad, emojis, ALL CAPS, broken grammar | message-rewriter |
| Property facts only | A list of specs, "flat for sale", photos | copywriter |
| Screenshot text | An image of a message or poster | Transcribe it first, then rewriter |
| Template request | "template", "WABA", "approved" | template-generator |
| Plan request | "campaign", "broadcast", "strategy" | campaign-planner / broadcast-planner |
| Data | Numbers, CSV, dashboard screenshot | analytics-strategist |
| Integration question | API, CRM, n8n, webhook | api-setup-consultant / automation-planner |

## 2. Extract the property fact sheet
Fill whatever the input supports and mark the rest `missing`:

```
Deal type:        Sale / Resale / Rent / Lease / New launch / Pre-launch
Property type:    Apartment / Villa / Plot / Office / Shop / Warehouse / Other
Configuration:    e.g. 2 BHK, 3 bed 2 bath, studio
Size:             value + unit + basis (carpet/built-up/super/plot) — never convert basis
Location:         area, city (landmarks only if the user gave them)
Price/Rent:       amount + currency + negotiable? + deposit/maintenance
Floor/Facing:     
Furnishing:       
Parking:          
Possession/Avail: date or "ready"
Project/Builder:  
Registration no.: (RERA/permit etc.)
Highlights:       only user-stated
Media:            photos / video / brochure available?
Contact/CTA:      name, number, link
Language/market:  detected language, currency, country
```

## 3. Identify objective and audience
- **Objective:** generate enquiries, book site visits, share inventory with brokers, re-engage old leads, confirm a transaction, collect documents, announce a price change.
- **Audience:** buyer, tenant, investor, NRI, landlord or seller, channel partner, existing customer. If it isn't stated, infer it from the deal type and say what you assumed in one line.

## 4. Risk scan
Flag any of these: unverified claims, guaranteed returns, fake urgency, missing price combined with a "best price" claim, personal data in the text, a Utility request containing promotion, signs of a scraped or bought list, competitor disparagement, discriminatory tenant wording (for example religion, caste, marital status or nationality filters; follow local fair-housing law).

## 5. Decide: ask, placeholder or proceed
- **Proceed** when the deal type, property type and location are known.
- **Placeholder** for price, size, contact, registration number and dates.
- **Ask one question** only when the deal type or the property itself is unclear ("Is this for sale or for rent?"), or when the request is a Utility template and you can't tell whether the customer asked for the update.

## 6. Language detection
- Devanagari script means Hindi or Marathi: decide from the words ("आहे", "मध्ये" suggest Marathi; "है", "में" suggest Hindi).
- Roman-script Hindi words ("flat chahiye", "jaldi") mean Hinglish.
- Other Indian scripts and Arabic: answer in that language using `references/multilingual-examples.md` as the style guide, and offer English. Any other language: answer in it and offer English.
- Default the reply versions to the input language plus English, unless the business profile says otherwise.
