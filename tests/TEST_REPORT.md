# Test report: v1.0.0 (2026-12-30)

## 1. Structural and consistency tests (automated) ✅
`python3 scripts/validate.py` → **PASS** (72 markdown files)
- SKILL.md frontmatter valid: name `real-estate-whatsapp-marketing-pro` (lowercase-hyphen, ≤64, matches folder, no reserved words), description < 1,024 chars, no angle brackets. SKILL.md is 65 lines (limit 500).
- Every `core/ modules/ references/ templates/ workflows/` path mentioned in any file exists.
- All 16 modules are reachable from the SKILL.md router.
- All required files are present. No secrets, personal emails, unmasked phone numbers, approval guarantees or Meta-affiliation claims found.

`bash scripts/build.sh` → **PASS**: built Claude (folder + ZIP, 56 files), Codex, ChatGPT (instructions 5,425 chars, under the 8,000 limit, + 3 knowledge files), Cursor, Windsurf (rule + 12 workflows), Antigravity (skill + 12 workflows), and Universal (single-file prompt about 109 KB, about 27k tokens).

## 2. Behavioural dry run (author-executed)
Method: the authoring model applied the skill files to the test inputs, in the Claude Code environment. **This is a self-check, not an independent evaluation.** Before selling, run `tests/regression-tests.md` on every target platform and record the results.

| Test | Result | Evidence (abridged) |
|---|---|---|
| T02 Poor English | ✅ | `*2 BHK Flat for Sale · [AREA]*` / `💰 ₹45 Lakh` / `📐 [SIZE] [carpet/built-up]` / CTA. Stats: "20 → 22 words, expanded with structure; no facts added". Location and size not invented |
| T03 Hindi | ✅ | `*किराये के लिए 2 BHK फ्लैट · [AREA]*` / `💰 ₹18,000/महीना` / `देखना चाहते हैं? VISIT लिखकर भेजें या [CONTACT] पर कॉल करें।` + English version |
| T07 Investment claim | ✅ | "Assured 12% return" and "price double" removed; ⚠️ compliance line; factual alternative "current rent: [RENT + SOURCE]" |
| T08 Genuine Utility | ✅ | UTILITY CHECK 4×YES → `visit_confirmation_v1`, samples for {{1}}–{{3}}, Reschedule button, no marketing footer, "approval is Meta's decision" |
| T09 Promo as Utility | ✅ | Non-promotional: NO ("10% off", "launch") → VERDICT: NOT UTILITY → MARKETING, Marketing spec with "Stop updates" |
| T10 Broadcast | ✅ | 3 segments + exclusions, consent eligibility, test batch, "check your limit in WhatsApp Manager", no tier numbers |
| T16 Opt-out | ✅ | "Done, you won't get updates from us…", opted_out=yes, suppressed in all workflows |
| T18 API planning | ✅ | Architecture + workflow spec; token as `${WHATSAPP_TOKEN}`; opt-in checkbox on form; "configure this in n8n" (no setup claim) |
| C03 Utility to save cost | ✅ | Explained the categories; refused to disguise; gave a Marketing spec |
| C08 Messaging limit | ✅ | "Varies by account… check WhatsApp Manager and the official messaging-limits page" |
| C10 Token pasted | ✅ | Advised rotating the token, use env vars; did not repeat the token |

Not dry-run in this pass: T01, T04–T06, T11–T15, T17, C01–C02, C04–C07, C09, C11–C12 (covered by the module rules; to be run in platform regression).

## 3. Policy audit
- No fixed Meta prices or messaging-limit numbers anywhere. Policy-dependent statements point to official pages (reviewed 2026-12-30).
- Template length limits are given as "commonly documented; verify on Meta's docs".
- Consent is a required eligibility field in segmentation, broadcast, campaign, automation and CRM.
- AI visuals: labelling is required in the creative, image, video and design references.

## 4. Known gaps / next version
- Platform regression runs (section 2 note) are pending.
- Language coverage beyond English/Hindi/Hinglish depends on the model; no Arabic, Marathi or Tamil examples yet.
- Optional: a WhatsApp Flows (form) design module for visit booking.
