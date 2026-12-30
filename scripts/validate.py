#!/usr/bin/env python3
"""Structural + consistency checks for the package. Usage: python3 scripts/validate.py"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
fails, notes = [], []
def fail(m): fails.append(m)

# 1. SKILL.md frontmatter
s = open("SKILL.md", encoding="utf-8").read()
m = re.match(r"^---\n(.*?)\n---\n", s, re.S)
if not m: fail("SKILL.md: missing YAML frontmatter")
else:
    fm = m.group(1)
    name = re.search(r"^name:\s*(.+)$", fm, re.M); desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not name or not desc: fail("SKILL.md: name/description required")
    else:
        n, d = name.group(1).strip(), desc.group(1).strip()
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", n) or len(n) > 64: fail(f"name invalid: {n}")
        if n != os.path.basename(ROOT): notes.append(f"name '{n}' != folder '{os.path.basename(ROOT)}' (OK only in dev checkout)")
        if any(w in n for w in ("claude", "anthropic")): fail("name contains reserved word")
        if len(d) > 1024: fail(f"description too long: {len(d)}")
        if "<" in d or ">" in d: fail("description contains angle brackets")
if s.count("\n") > 500: fail("SKILL.md over 500 lines")

# 2. Every referenced path exists
md_files = [os.path.join(dp, f) for dp, _, fs in os.walk(ROOT) for f in fs
            if f.endswith((".md", ".mdc")) and "/dist/" not in dp + "/" and "/.git" not in dp]
ref_re = re.compile(r"`?((?:core|modules|references|templates|workflows|tests|platforms)/[a-z0-9\-/]+\.md)`?")
for f in md_files:
    txt = open(f, encoding="utf-8").read()
    for r in set(ref_re.findall(txt)):
        if "*" in r: continue
        if not os.path.exists(os.path.join(ROOT, r)):
            fail(f"{os.path.relpath(f)} references missing {r}")
# bare module names like `template-generator.md`
names = {os.path.basename(p) for p in md_files}
bare = re.compile(r"`([a-z0-9\-]+\.md)`")
for f in md_files:
    for r in set(bare.findall(open(f, encoding="utf-8").read())):
        if r not in names and r not in ("business-profile.md", "<name>.md", "compact-prompt.md", "gpt-instructions.md"):
            fail(f"{os.path.relpath(f)} mentions unknown file {r}")

# 3. Router covers every module
for mod in os.listdir("modules"):
    if f"modules/{mod}" not in s and mod not in s: fail(f"router/SKILL.md never routes to modules/{mod}")

# 4. Required structure
required = ["README.md","LICENSE","CHANGELOG.md","CONTRIBUTING.md","SKILL.md","QUICK_START.md","INSTALLATION.md",
            "USER_GUIDE.md","EXAMPLES.md","FAQ.md","tests/test-cases.md","tests/quality-checklist.md",
            "tests/compliance-tests.md","tests/regression-tests.md"]
for r in required:
    if not os.path.exists(r): fail(f"missing {r}")

# 5. Secrets / private data / forbidden promises
bad = [(r"EAA[A-Za-z0-9]{20,}", "looks like a Meta access token"),
       (r"sk-[A-Za-z0-9]{20,}", "looks like an API key"),
       (r"[A-Za-z0-9._%+-]+@gmail\.com", "personal email"),
       (r"\+?\d{10,13}(?!\d)", "unmasked phone number"),
       (r"(?i)guaranteed approval|approval guaranteed", "approval guarantee"),
       (r"(?i)official meta partner|endorsed by meta|meta[- ]certified", "affiliation claim")]
for f in md_files + ["LICENSE"]:
    txt = open(f, encoding="utf-8").read()
    for pat, why in bad:
        for hit in re.findall(pat, txt):
            fail(f"{os.path.relpath(f)}: {why}: {hit}")

# 6. Empty files
for f in md_files:
    if os.path.getsize(f) < 200: fail(f"{os.path.relpath(f)} is nearly empty")

print(f"Checked {len(md_files)} markdown files.")
for n in notes: print("NOTE:", n)
if fails:
    print(f"FAIL ({len(fails)}):"); [print(" -", x) for x in fails]; sys.exit(1)
print("PASS: all structural and consistency checks")
