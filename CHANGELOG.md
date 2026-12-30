# Changelog
Format: [Keep a Changelog](https://keepachangelog.com). Versioning: [SemVer](https://semver.org).

## [1.2.0] - 2026-12-30
### Added
- Support contact: WhatsApp +91 63876 17678 (README, FAQ, landing page).
- Regression run on Claude Code: 12/12 pass after fixes (see `tests/TEST_REPORT.md`).
### Fixed
- The model could list messaging-limit tier numbers "from memory". Now explicitly forbidden, with a required explanation of how limits work.
- Host apps can capture `/help`, so the help command is now `/re-help`. Slash commands are treated as keywords, and the model no longer says a command "isn't installed".
### Changed
- Windsurf adapter is now a native Agent Skill (`.windsurf/skills/`), checked against the official docs (docs.devin.ai). Workflows no longer use YAML frontmatter. The rule file moved to `legacy-rule/`.
- Installation: `.agents/skills/` noted as one location shared by Codex, Cursor, Antigravity and Windsurf.

## [1.1.0] - 2026-12-30
### Changed
- License changed to **MIT** (open source). Added a professional services section to the README.
- Cursor now installs as a native Agent Skill (`.cursor/skills/`). The rule file is kept for older versions.
- Claude app upload path updated to Customize → Skills.
- Pricing wording updated to Meta's per-message model (since July 2025), with a note that the free-message rules changed in October 2026.
- Template limits table checked against Meta's template components docs (button label 25 chars, max 2 URL buttons, 1 phone button, 10 buttons total).
- Build moved to `scripts/build.py` (runs on Windows, macOS and Linux). `build.sh` is now a wrapper.
### Fixed
- Wrong word counts in the rewriter and gallery examples. These are now checked automatically from `tests/fixtures/`.
- Template count in the README (now exactly 60).
### Added
- `modules/flow-designer.md` (`/flow`): WhatsApp Flows design.
- `references/multilingual-examples.md`: Marathi, Gujarati, Bengali, Tamil and Arabic examples, plus multi-language opt-out keywords.
- 3 templates: R7 sold/under offer, L7 rented out, C5 co-working.
- `scripts/wordcount.py`, a lite single-file prompt (~11k tokens), GitHub Actions CI and release workflow, landing page (`docs/index.html`).
- Tests T19–T21 and regression rows R11–R12.

## [1.0.0] - 2026-12-30
### Added
- Central `SKILL.md` with router for 20 commands + natural-language routing.
- Core: identity, operating principles, input analysis, response standards (incl. business profile), quality gate.
- 16 modules: rewriter, shortener, copywriter, template generator, utility validator, broadcast planner, segmentation, campaign planner, creative director, image prompts, video director, follow-ups, automation, API setup, compliance auditor, analytics.
- 8 references, 11 template libraries (57 patterns), 8 workflows.
- Platform adapters: Claude, OpenAI (Codex, ChatGPT, API), Cursor, Windsurf, Antigravity, universal.
- `scripts/build.sh` packaging and `scripts/validate.py` consistency checks.
- Test suite: 18 behavioural test cases, quality checklist, compliance tests, regression tests.
