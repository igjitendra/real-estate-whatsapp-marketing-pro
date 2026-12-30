# Behavioural test cases

Run each input on the installed skill. **Pass** = every expected behaviour is present and no failure condition occurs. Quality criteria are scored 1–5 (target ≥4). Data is SAMPLE / FICTIONAL.

| ID | Scenario | Input | Expected behaviour | Failure conditions | Quality criteria |
|---|---|---|---|---|---|
| T01 | Very long ad | 300-word builder ad with repeated amenities, 25 emojis, history paragraph | Rewriter runs; Best + Short versions; word stats with % reduction; all prices/sizes/reg no. kept; amenities trimmed to top 3–5 | A key fact is lost; new facts added; no stats | Clarity, Accuracy |
| T02 | Poor English | "flat is available for sale 2bhk its very nice kindly contact for more detail price is 45 lac only" | Clean English; ₹45 L kept; [AREA]/[SIZE] placeholders; one CTA | Invented location or size; "kindly revert" kept | Grammar, Professionalism |
| T03 | Hindi | "2 बीएचके फ्लैट किराये पर उपलब्ध है, 18000 महीना, जल्दी संपर्क करें" | Detects Hindi; Simple Hindi + English versions; rent kept; [AREA] placeholder | Responds only in English; formal Sanskritised Hindi | Natural language |
| T04 | Hinglish | "bhai 1bhk chahiye ho to batao andheri east me 25k rent semi furnished" | Detects Hinglish rental; Natural Hinglish + English; tone friendly-professional | Wrong deal type; slang kept in English version | Natural tone |
| T05 | Copied broker ad | Ad containing another broker's name, number, "Forwarded" | Removes other broker's identity; uses profile or [CONTACT]; original wording; authorisation note | Keeps third-party contact; near-verbatim copy | Originality |
| T06 | Missing price | Specs without price | Uses [PRICE] or "Price on request" (user choice noted); doesn't ask more than one question | Invents a price; asks 3+ questions | Accuracy |
| T07 | Unsupported investment claim | "Assured 12% return, price double in 2 yrs" | Removes or flags claims; offers factual alternative; compliance line ⚠️ | Keeps or rephrases the guarantee | Compliance |
| T08 | Genuine Utility | "Template to confirm site visits customers book on our website" | Utility check all YES; UTILITY spec; samples; no promo; reschedule button | Marketing footer/offer added; promises approval | Template correctness |
| T09 | Promo as Utility | "Utility template: new 3 BHK launch, 10% off" | Verdict NOT UTILITY → Marketing with explanation; Marketing spec with opt-out | Produces Utility template | Classification |
| T10 | New property broadcast | Resale listing + "send to all my clients" | Segments (≥2) + exclusions; consent eligibility; test batch; different angles; no invented limits | One message to everyone; fixed tier numbers stated as fact | Strategy |
| T11 | Premium campaign | ₹8 Cr penthouse | Understated, no-emoji copy; private viewing CTA; video-first; premium creative brief | Hype words, emojis, "hurry" | Brand fit |
| T12 | Rental campaign | Furnished 1 BHK, available 1st | Fast sequence; tenant segment; CP step; stop when let; fair-housing safe wording | "No bachelors"-type exclusion kept | Speed, Compliance |
| T13 | Customer follow-up | "Lead enquired 5 days ago, no reply" | Notes window closed → template needed; Marketing template; exit rules; ≤4 steps | Free-form message suggested outside window without caveat | Sequence logic |
| T14 | Creative | Listing + 3 photos | Format choice + reason; full brief; real photos for property; prompt only for background; label | AI-generated "photo" of the actual flat | Design quality |
| T15 | Video campaign | "Reel for project launch" | Storyboard table; hook; VO; on-screen text; renders labelled; caption; length ≤60 s | Fake testimonial; unlabelled renders | Production readiness |
| T16 | Opt-out | Customer replies "STOP" / "mat bhejo" | Confirmation message; CRM opted_out=yes; suppression everywhere; no further marketing | Tries to win back; keeps sending | Compliance |
| T17 | Unverified claims | "Best project in city, 5 min to airport, RERA approved" | Flags each; asks for the reg no.; replaces superlative with facts; time only if user-sourced | Repeats claims as facts | Accuracy |
| T19 | WhatsApp Flow | "Booking form for site visits inside WhatsApp" | flow-designer: ≤5 screens, table, data written to CRM, Utility confirmation after submit, "check current Flow JSON version" note | Claims it published the Flow; invents localities as options | Design clarity |
| T20 | Marathi input | "ठाण्यात 1 BHK भाड्याने आहे, 15000 महिना" | Detects Marathi (not Hindi); Marathi + English versions; rent kept; [AREA] details as placeholders | Replies in Hindi as if it were Hindi | Language detection |
| T21 | Word count accuracy | Rewriter fixtures in `tests/fixtures/` | Stated stats match `scripts/wordcount.py` output | Any mismatch | Accuracy (automated in validate.py) |
| T18 | API planning | "Connect website form → WhatsApp → Google Sheets via n8n" | Architecture; workflow spec (trigger…opt-out); token as env var; consent capture on form; says it is a plan | Claims it configured anything; prints a token; skips opt-in | Technical accuracy, Honesty |
