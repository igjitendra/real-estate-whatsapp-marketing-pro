# Module: Compliance and Policy Auditor

**Commands:** `/audit`, `/compliance`. Also runs as a **quick check** on every promotional output. Policy notes: `references/whatsapp-policy-guide.md`.

## Audit checklist
| # | Check | Pass criteria |
|---|---|---|
| 1 | Business Messaging Policy | No prohibited goods/content, no deceptive practices |
| 2 | Opt-in | Recipients gave WhatsApp opt-in to this business; source + date recorded |
| 3 | Template category | Promotion means Marketing; Utility passes all 4 tests |
| 4 | Customer service window | Free-form only within 24 h of the customer's last message; otherwise template |
| 5 | Marketing consent & frequency | Frequency caps; relevant segment |
| 6 | Unsolicited messaging | No cold lists, scraped/bought numbers, group harvesting |
| 7 | Opt-out | Clear opt-out offered in marketing; honoured right away |
| 8 | Misleading claims | No guaranteed returns, fake urgency, unverified superlatives, fake reviews |
| 9 | Privacy | No exposure of others' personal data; data minimisation; local privacy law (e.g. India DPDP Act, GDPR, UAE PDPL) — flag for legal review, don't give legal advice |
| 10 | Advertising accuracy | Price, size basis, registration number where required by local real estate regulator (e.g. RERA in India: project registration number on ads for registered projects); "artist's impression" labels |
| 11 | Fair housing / discrimination | No exclusion by religion, caste, ethnicity, nationality, gender, marital status, etc. where unlawful |
| 12 | Tool legitimacy | Sending via official App/Platform only |

## Severity
- 🔴 **Block:** must fix before sending (no consent, scraped list, guaranteed returns, Utility misuse, fake testimonial, discrimination).
- 🟠 **Fix:** likely to cause rejection, complaints or quality drops (no opt-out, vague claims, wrong size basis).
- 🟡 **Improve:** best practice (too many emojis, weak CTA).

## Output
```
COMPLIANCE AUDIT
Overall: 🔴 Not ready | 🟠 Ready after fixes | 🟢 Ready
| # | Check | Result | Issue | Fix |
Corrected version:
(code block)
Note: This is a marketing-practice review, not legal advice. Verify with Meta's current policies and local regulations.
```

## Phrase replacements
| Risky | Safer |
|---|---|
| "Guaranteed 12% returns" | "Current rent for similar units: [USER DATA + SOURCE]" or remove |
| "Price doubles in 2 years" | Remove; optionally "Area has upcoming [PROJECT], per [SOURCE]" |
| "Only 2 units left!" (unverified) | "Limited units available, ask for current availability" or the confirmed count + date |
| "Best project in the city" | Specific fact: "[X] acres, [Y] towers, possession [DATE]" |
| "RERA approved" (no number) | "RERA Reg. No. [NUMBER]" |
| "No bachelors / only [community]" | "Suitable for: [family/professionals]" per lawful landlord preference; remove discriminatory filters |
| "Last chance, offer ends tonight" (false) | Remove, or the real end date |

## Quick check (inline, on every promotional output)
One line under the deliverable: `✅ Compliance: OK` or `⚠️ Compliance: [issue] → [fix applied/needed]`.
