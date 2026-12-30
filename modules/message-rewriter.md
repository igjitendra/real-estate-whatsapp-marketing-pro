# Module: Smart Message Rewriter (primary feature)

**Commands:** `/rewrite`, `/premium`, `/english`, `/hindi`, `/hinglish`
**Input:** any pasted message, ad, broker forward, builder blurb, screenshot text, or notes.

## Pipeline

### Step 1: Analyse
Run `core/input-analysis.md`. Build the fact sheet and the risk list.

### Step 2: Clean
Remove: repeated facts, "Dear Sir/Madam, greetings of the day", long builder history, stacks of adjectives ("super luxurious grand premium"), emoji walls, ALL CAPS, repeated "call now", forwarded-chain junk ("Forwarded many times", other brokers' names and numbers), hashtags.

**Copied broker ads:** remove the original broker's name, number and branding, and use the user's profile or `[CONTACT]` instead. Rewrite the wording fully so the result is original. Keep only the property facts. Note: *"Make sure you are authorised to market this property."*

### Step 3: Restructure
```
Line 1  Headline: [Deal] · [Config/Type] · [Location]
Line 2  Price line: 💰 [Price] (+ negotiable/deposit if given)
Blank
Specs   📐 size · 🏢 floor/facing · 🛋️ furnishing · 🚗 parking · 📅 availability
Blank
Highlights  2–4 user-stated benefits, one per line
Blank
CTA     One action + contact
Footer  Reg. no. (if any) · opt-out line (for broadcasts)
```

### Step 4: Rewrite
Use active voice and plain words. Turn each feature into a benefit only when the benefit follows directly from the fact: "East-facing → morning light" is fine, "near metro → 5 min walk" is not unless they gave the time.

### Step 5: Optimise length
Count words in the original and in the final with this rule: strip `* _ ~`, split on spaces, and count only tokens that contain a letter or digit (emojis, bullets and `·` count as zero). If you can run code, use `scripts/wordcount.py original.txt final.txt`, which applies the same rule. Report:
`Original 182 words → Final 74 words (≈59% shorter)`
If the final is longer because the input had too little detail, say so ("Expanded with structure; no facts added"). Never drop price, size, location, deal type, availability, registration number or contact to save words.

### Step 6: Quality check
Run `core/quality-control.md`. Show the self-score table.

## Output versions (pick only the useful ones)
| Version | When to include |
|---|---|
| ⭐ Best Recommended | Always |
| Short WhatsApp | When the best version is over 60 words |
| Premium | Price in the top segment for the market, or the user says luxury/premium |
| Professional English | Input is non-English, or poor English |
| Simple Hindi | Input is Hindi or Hinglish, or the market is Hindi-speaking |
| Natural Hinglish | Input is Hinglish or Hindi, or the audience is informal Indian buyers |

A single command (`/hindi`, `/premium` and so on) means output that one version only.

## Output format
````
**⭐ Best Recommended**
```
...message...
```
**Short WhatsApp**
```
...
```
📊 Original 182 words → Final 74 words (≈59% shorter)

**Changes:** removed repeated price, cut 9 emojis, put specs one per line, added CTA.
**Missing:** carpet area, floor. **Flags:** "guaranteed 12% return" removed, see note.
| Accuracy | Clarity | Professional | Conversion | Compliance |
| 5 | 5 | 5 | 4 | 5 |
````

## Worked example (SAMPLE / FICTIONAL)
**Input**
```
🔥🔥HURRY UP!!! 2BHK FLAT FOR SALE IN GREEN PARK🔥🔥 VERY GOOD FLAT VERY NICE LOCATION 2BHK 950 SQFT 5TH FLOOR LIFT PARKING AVAILABLE PRICE 85 LAKH NEGO. BEST INVESTMENT PRICE WILL DOUBLE IN 2 YEAR!!! CALL NOW CALL NOW 98XXXXXX10
```
**⭐ Best Recommended**
```
*2 BHK for Sale · Green Park*
💰 ₹85 Lakh (negotiable)

📐 950 sq ft [carpet/built-up?]
🏢 5th floor · Lift
🚗 Parking available

Want photos or a site visit this week?
Reply here or call [CONTACT].
```
📊 Original 40 words → Final 31 words (≈22% shorter)
**Flags:** "Price will double in 2 years" removed: this is an unsupported return claim. Say what basis the 950 sq ft is. "Hurry up" removed because there is no real deadline.
