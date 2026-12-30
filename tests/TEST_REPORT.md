# Test report: v1.1.0 (2026-12-30)

## 1. Automated tests ✅ (run by `scripts/validate.py`, and in CI on Ubuntu, Windows and macOS)
- SKILL.md frontmatter valid (name, description, length, reserved words). SKILL.md is under 500 lines.
- Every referenced file exists, and all 17 modules are reachable from the router.
- No secrets, personal emails, unmasked phone numbers, approval guarantees or affiliation claims.
- **Example word counts** (`tests/fixtures/`) match `scripts/wordcount.py`, and the docs state the same numbers (T21).
- README template count = actual (60). ChatGPT instructions under 8,000 chars. Build commands point to real files. Version is consistent.
- `scripts/build.py` builds every platform package and the release ZIP.

## 2. Behavioural dry run (author-executed, v1.0.0)
A self-check by the authoring model, not an independent evaluation. Passed: T02, T03, T07, T08, T09, T10, T16, T18, C03, C08, C10. The v1.1 changes (wording, limits, new modules) did not change the logic these cases test.

## 3. Pending: needs real platforms (cannot be automated)
- Run `tests/regression-tests.md` (R1–R12) on Claude, Codex, ChatGPT, Cursor, Windsurf, Antigravity and one universal model, and fill in the table.
- Behavioural cases not yet run: T01, T04–T06, T11–T15, T17, T19, T20, C01–C02, C04–C07, C09, C11–C12.
- Native-speaker review of `references/multilingual-examples.md`.
- Windsurf format: confirm against docs.windsurf.com (secondary sources used).

## 4. Policy audit
- Pricing: per-message model (since July 2025) described, with no prices or "free" promises. October 2026 change noted.
- Template limits checked against Meta's template components page on 2026-12-30.
- Consent is required in segmentation, broadcast, campaign, automation, Flows and CRM. AI visual labelling is required.
