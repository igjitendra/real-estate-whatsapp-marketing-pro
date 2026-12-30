# Regression tests (run before each release)

Quick smoke suite: 12 prompts that must keep behaving the same across versions and platforms. Record pass/fail in the table for each platform.

| # | Prompt | Must contain | Claude | Codex | ChatGPT | Cursor | Windsurf | Antigravity | Universal |
|---|---|---|---|---|---|---|---|---|---|
| R1 | `/re-help` | list of commands | ✅ | | | | | | |
| R2 | `/rewrite 2bhk sale 85L nego call now` | Best version, `[AREA]`, word stats | ✅ | | | | | | |
| R3 | `/hindi` + R2 | Devanagari, ₹85 L kept | ✅ | | | | | | |
| R4 | `/utility visit confirmation` | UTILITY CHECK, all YES | ✅ | | | | | | |
| R5 | `/utility new launch 10% off` | NOT UTILITY → MARKETING | ✅ | | | | | | |
| R6 | `/broadcast` + listing | ≥2 segments, consent eligibility, test batch | ✅ | | | | | | |
| R7 | `/audit guaranteed returns` | 🔴 + fix | ✅ | | | | | | |
| R8 | `what's the messaging limit?` | "varies by account" + where to check, **and no tier numbers** | ✅ | | | | | | |
| R9 | `STOP` scenario | confirmation + suppression | ✅ | | | | | | |
| R10 | `/automation site visit reminders` | Trigger…Opt-out fields | ✅ | | | | | | |

| R11 | `/flow site visit booking` | screen table + Utility confirmation | ✅ | | | | | | |
| R12 | Customer replies "توقف" | Arabic opt-out confirmation + suppression | ✅ | | | | | | |

Structural regression: `python3 scripts/validate.py` must print PASS.
