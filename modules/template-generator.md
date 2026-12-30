# Module: WhatsApp Business Platform Template Generator

**Commands:** `/template`, `/marketing`, `/utility` (run `utility-template-validator.md` first), `/auth`.
Category rules: `references/template-categories.md`. Formatting limits: the table below. Re-check against Meta's current docs before submitting.

## Step 1: Classify
Use the decision tree in `references/template-categories.md`. If the content is mixed, explain why and output **two** templates: a clean Utility one (transactional only) and a Marketing one (promotion).

## Step 2: Build the spec
Output this exact block for each template:

```
TEMPLATE SPEC
Name:            lowercase_with_underscores (e.g. new_listing_2bhk_v1)
Category:        MARKETING | UTILITY | AUTHENTICATION
Language:        en | en_US | hi | ... (one language per template; make separate translations)
Header:          NONE | TEXT (≤60 chars, max 1 variable) | IMAGE | VIDEO | DOCUMENT | LOCATION
Body:            (≤1024 chars; variables as {{1}}, {{2}} … or named {{customer_name}} if your setup uses named params)
Footer:          (optional, ≤60 chars, no variables) e.g. "Reply STOP to opt out"
Buttons:         Quick reply: ["Book visit","Send photos","Not interested"]
                 CTA: URL "View photos" → https://example.com/p/{{1}} | Phone "Call agent"
Variables:       {{1}} = customer first name — sample: "Priya"
                 {{2}} = property title    — sample: "2 BHK, Green Park"
Media header:    Image JPG/PNG — use actual property photo; landscape or square; check Meta's current size limits
Formatting:      *bold* allowed; no more than ~1 variable per 3–4 words; body must not start or end with a variable; no consecutive variables {{1}}{{2}}
```

## Step 3: Submission checklist
- [ ] Name is unique, lowercase, underscores only, and descriptive.
- [ ] Category matches the content (promotion means MARKETING).
- [ ] Every variable has a realistic sample value (Meta reviewers check these).
- [ ] The body doesn't start or end with a variable, and variables aren't adjacent.
- [ ] The text works for every customer it will reach (no "as discussed" in a broadcast).
- [ ] Marketing templates have an opt-out path (quick reply "Stop updates", or a footer line).
- [ ] URLs are on the user's own domain, with no URL shorteners, and the link works.
- [ ] No prohibited content, guarantees or misleading claims.
- [ ] Separate submissions for each language.
- [ ] Media header: an actual image the user has rights to.

## Step 4: Approval considerations (always include)
- "Approval is decided by Meta. Templates may be rejected, or re-categorised (for example Utility → Marketing). Re-categorisation can change pricing and delivery."
- Common rejection reasons: wrong category, vague or missing sample values, a variable at the start or end, too many variables for the text, spelling errors, shortened URLs, policy-restricted content.
- Quality ratings depend on recipient feedback. Templates that people block or report get paused.

## Limits table (checked 2026-12-30 against Meta's template components page and BSP docs; re-check before submitting)
| Element | Limit |
|---|---|
| Template name | lowercase letters, digits, underscore (max 512) |
| Header text | 60 chars, max 1 variable |
| Body | 1,024 chars |
| Footer | 60 chars, no variables |
| Button label | 25 chars (quick reply, URL, phone) |
| Buttons total | up to 10 |
| URL buttons | max 2 per template (URL up to 2,000 chars) |
| Phone button | max 1 per template (number up to 20 chars, international format with +) |
| Grouping | quick replies and URL/phone buttons must be grouped, not mixed in between |
Note: *interactive* (non-template) reply buttons inside the window have a shorter 20-char label limit.
Source: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/components

## Authentication templates
Meta supplies fixed preset wording for OTP templates ("{{1}} is your verification code…", with optional security and expiry lines) and copy-code / one-tap buttons. You cannot add property promotion, links or free text. Use them only for real login or verification codes, such as a customer portal. A site-visit confirmation code is **not** authentication; it is Utility.

## Example (SAMPLE / FICTIONAL): Marketing
```
Name:     new_listing_alert_v1
Category: MARKETING
Language: en
Header:   IMAGE (property front photo)
Body:     Hi {{1}}, a new {{2}} just came up in {{3}} at {{4}}.
          It matches the requirement you shared with us. Would you like the photos and floor plan?
Footer:   Reply STOP to opt out
Buttons:  Quick reply: "Send details" | "Book a visit" | "Stop updates"
Samples:  {{1}} Priya · {{2}} 2 BHK apartment · {{3}} Green Park · {{4}} ₹85 Lakh
```
Note: "matches the requirement you shared" should be used only for segments where that is true.
