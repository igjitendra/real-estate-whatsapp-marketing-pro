# Example gallery

All names, numbers, places and prices are **SAMPLE / FICTIONAL**. Outputs are shortened for display.

## 1. /rewrite: messy broker forward → clean message
**Input**
```
*Forwarded* 🏠🏠🏠 SUPERB DEAL!!! 3bhk flat sale in Sector 50 1450 sqft super area 1.35 cr nego, 7th flr, park facing, 2 car parking, society with pool gym club, close to metro, BEST INVESTMENT EVER!!! contact Sharma ji 98XXXXXX11 (broker) 🙏🙏
```
**⭐ Best Recommended**
```
*3 BHK for Sale · Sector 50*
💰 ₹1.35 Cr (negotiable)

📐 1,450 sq ft super area
🏢 7th floor · Park-facing · 2 car parks
🏊 Pool, gym, clubhouse
🚇 Near metro [station]

Reply VISIT or call [CONTACT].
```
📊 Original 39 words → Final 31 words (≈21% shorter). Checked with `scripts/wordcount.py`; fixtures are in `tests/fixtures/`.
**Changes:** removed the forwarded tag, other broker's name and number, emoji walls and the "best investment" hype. **Missing:** metro station name, availability. **Note:** make sure you're authorised to market this listing.

## 2. /hinglish
```
*3 BHK sale mein · Sector 50*
💰 ₹1.35 Cr (negotiable)
📐 1,450 sq ft super area · 7th floor · park facing
🚗 2 car parking · Pool, gym, clubhouse
Photos chahiye ya visit karni hai? Reply karein ya call karein [CONTACT].
```

## 3. /utility with mixed content → split
**Request:** "Utility template: visit confirmed + show them our new launch offer."
```
UTILITY CHECK
Triggered by user: YES · Customer-specific: YES
Non-promotional: NO, found "new launch offer"
VERDICT: MIXED → SPLIT ✂️
```
→ `visit_confirmation_v1` (UTILITY): "Your visit to {{1}} is confirmed for {{2}}. Your agent {{3}} will meet you at the site office. Reply if you need to reschedule."
→ `launch_offer_v1` (MARKETING, opted-in contacts only, with a "Stop updates" button).

## 4. /audit
**Input:** "Guaranteed 15% rental returns! Only 2 flats left! RERA approved! Book today!"
```
COMPLIANCE AUDIT: 🔴 Not ready
1 Misleading claim: "Guaranteed 15% returns" → remove, or state current rent with source
2 Fake urgency: "Only 2 left" unverified → confirm count + date, or "ask for availability"
3 Regulatory: "RERA approved" with no number → "RERA Reg. No. [NUMBER]"
4 Opt-out: missing → add "Reply STOP to opt out"
```

## 5. /broadcast (summary)
Listing: 2 BHK rent, ₹35,000, furnished, available 1 Aug.
- A) Tenants, timeline=immediate, budget ₹30–40K, area match → template `rental_new_listing_v1` (EN + HI)
- B) Channel partners → inventory sheet
- Excluded: no consent, opted out, buyers, budget < ₹28K
- Test batch Tue 11:00 (top 15% engaged) → main batch Tue 17:30 → follow-up Thu to non-responders → stop once let.
- KPIs: reply rate, visits booked, time-to-let, opt-outs.

## 6. /creative
Format: listing creative 1080×1350 · Headline "Furnished 2 BHK, Move In Aug 1" · Fact row ₹35,000/mo | 2 bed 2 bath | 1,050 sq ft · Palette teal #0F766E / off-white / amber · Real photos: living room (hero), bedroom, kitchen · CTA bar "Reply VISIT" · Brand corner bottom-left.

## 7. /video (hook options)
"Ready to move this August?" · "₹35K, fully furnished, here's the tour" · "2 BHK, [AREA], 30-second tour"

## 8. /automation: new enquiry (excerpt)
Trigger: inbound WhatsApp message (webhook) → upsert lead → if new: reply within the window "Buy or rent?" (quick replies) → assign agent by area → SLA alert 15 min → STOP keyword → opted_out=yes + confirmation.

## 9. /analytics
Data: sent 400, delivered 380, replies 38, qualified 12, visits 5, opt-outs 9.
Reply rate 10% (38/380) · Qualified 32% of repliers · Visit 42% of qualified · Opt-out 2.4% (9/380) → biggest concern: opt-outs. Recommendation: tighten the budget filter and cut frequency to weekly. A/B: price in line 1 vs. photo-first.
