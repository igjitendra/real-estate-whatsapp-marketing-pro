# Contributing and maintenance

Contributions are welcome under the MIT license: fixes, new templates, new languages, platform adapters.
1. Fork, then create a branch.
2. Edit the core files (see below).
3. Run `python3 scripts/validate.py` and `python3 scripts/build.py`. CI runs both on every PR.
4. Open a PR describing what changed and which tests you ran.
Native-speaker reviews of `references/multilingual-examples.md` are especially welcome.

## Golden rules
1. **Edit the core, not the builds.** Content lives in `SKILL.md`, `core/`, `modules/`, `references/`, `templates/`, `workflows/`. `dist/` is generated.
2. **One fact, one home.** Policy facts go in `references/whatsapp-policy-guide.md`, categories in `references/template-categories.md`, field names in `references/crm-data-structure.md`. Modules link to them rather than repeating them.
3. **No hard-coded prices, limits or tier numbers** from Meta. Point to the official pages. (Template format limits are the one exception: keep the table in `modules/template-generator.md` in line with Meta's components page.)
4. **Samples are fictional** and labelled. No real people, phone numbers or private businesses.
5. Keep `SKILL.md` under 500 lines and the description under 1,024 characters.
6. Any example that states word counts must have fixtures in `tests/fixtures/` and an entry in `tests/fixtures/expected.json`.

## Release checklist
- [ ] Re-verify every official link in `references/whatsapp-policy-guide.md` and update "Last reviewed".
- [ ] Re-check the platform formats (links in each `platforms/*/README.md`).
- [ ] `python3 scripts/validate.py` passes.
- [ ] Run `tests/regression-tests.md` on at least 2 platforms.
- [ ] Bump `metadata.version` in `SKILL.md` and add a CHANGELOG entry.
- [ ] `python3 scripts/build.py` creates the ZIP.
- [ ] Push a tag `vX.Y.Z`: the release workflow builds and attaches the ZIP to a GitHub Release.

## Adding a module
1. Create `modules/<name>.md` (purpose, command, process, output format, an example).
2. Add a router row in `SKILL.md`.
3. Add a workflow if it is multi-step, plus test cases in `tests/test-cases.md`.
4. Add the command to the README command reference and, if it is common, to `COMMANDS` in `scripts/build.py`.
