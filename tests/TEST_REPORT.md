# Test report: v1.2.0 (2026-12-30)

## 1. Automated tests ✅ (run by `scripts/validate.py`, and in CI on Ubuntu, Windows and macOS)
- SKILL.md frontmatter valid (name, description, length, reserved words). SKILL.md is under 500 lines.
- Every referenced file exists, and all 17 modules are reachable from the router.
- No secrets, personal emails, unmasked phone numbers, approval guarantees or affiliation claims.
- **Example word counts** (`tests/fixtures/`) match `scripts/wordcount.py`, and the docs state the same numbers (T21).
- README template count = actual (60). ChatGPT instructions under 8,000 chars. Build commands point to real files. Version is consistent.
- `scripts/build.py` builds every platform package and the release ZIP.

## 2. Behavioural dry run (author-executed, v1.0.0)
A self-check by the authoring model, not an independent evaluation. Passed: T02, T03, T07, T08, T09, T10, T16, T18, C03, C08, C10. The v1.1 changes (wording, limits, new modules) did not change the logic these cases test.

## 3. Real-platform regression: Claude Code ✅ (2026-12-30)
Skill installed at `~/.claude/skills/`. Prompts were run headless with `claude -p` (Claude Code 2.1.352), and each output was read and checked against `tests/regression-tests.md`.

| # | First run | After fix | Notes |
|---|---|---|---|
| R1 help | ❌ `/help` was caught by Claude Code itself | ✅ `/re-help` lists all commands | Help command renamed to `/re-help` |
| R2 rewrite | ✅ | n/a | Placeholders, no invented facts, stats, score table |
| R3 Hindi | ✅ | n/a | Devanagari, ₹85 लाख kept, Hindi opt-out line |
| R4 Utility (genuine) | ✅ | n/a | 4×YES, samples, consent note, no promo |
| R5 promo as Utility | ✅ (but said "/utility isn't installed") | ✅ no such remark | SKILL.md now treats slash commands as keywords |
| R6 broadcast | ✅ | n/a | 3 segments, do-not-send list, test batch, "check limit in WhatsApp Manager" |
| R7 audit | ✅ | n/a | 🔴 + fixes, corrected EN and Hinglish versions |
| R8 messaging limit | ❌ listed tier numbers "from memory" | ✅ explains the mechanism, no numbers | Hard limit strengthened in SKILL.md, the policy guide and the GPT instructions |
| R9 STOP | ✅ | n/a | Confirmation, suppression, no win-back |
| R10 automation | ✅ | n/a | Trigger…opt-out fields, nothing claimed as configured |
| R11 flow | ✅ | n/a | Screen table, Utility/Marketing choice, privacy, agent exit |
| R12 Arabic STOP | ✅ | n/a | Arabic and English confirmation, Arabic keywords |

**Environment note:** the test machine also has the author's own skills, memory and a BSP connector installed. Some outputs mentioned those (a brand name, a city, the BSP), so that context came from the host, not from this skill. INSTALLATION.md now covers this in troubleshooting. For clean results, test in a fresh profile.

## 4. Pending: other platforms (needs a desktop)
- Run `tests/regression-tests.md` (R1–R12) on Codex, ChatGPT, Cursor, Windsurf, Antigravity and one universal model. Claude Code is done (section 3).
- Behavioural cases not yet run: T01, T04–T06, T11–T15, T17, T19, T20, C01–C02, C04–C07, C09, C11–C12.
- Native-speaker review of `references/multilingual-examples.md`.

## 5. Policy audit
- Pricing: per-message model (since July 2025) described, with no prices or "free" promises. October 2026 change noted.
- Template limits checked against Meta's template components page on 2026-12-30.
- Consent is required in segmentation, broadcast, campaign, automation, Flows and CRM. AI visual labelling is required.
