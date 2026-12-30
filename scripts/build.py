#!/usr/bin/env python3
"""Build platform packages into dist/ from the shared core.

Cross-platform (Windows, macOS, Linux). Needs only Python 3.8+.
Usage: python3 scripts/build.py   (Windows: py scripts\\build.py)
"""
import os, re, shutil, zipfile, glob
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "real-estate-whatsapp-marketing-pro"
DIST = ROOT / "dist"
CONTENT = ["SKILL.md", "LICENSE", "core", "modules", "references", "templates", "workflows"]
VERSION = re.search(r"^  version:\s*(\S+)", (ROOT / "SKILL.md").read_text(encoding="utf-8"), re.M).group(1)

# Workflow shortcuts for Windsurf / Antigravity: (command, description, files)
COMMANDS = [
    ("rewrite", "Rewrite a pasted property message into professional WhatsApp versions", ["workflows/rewrite-message.md", "modules/message-rewriter.md"]),
    ("short", "Shorten a property message without losing key facts", ["modules/message-shortener.md"]),
    ("template", "Create a WhatsApp Business Platform template spec", ["workflows/create-template.md", "modules/template-generator.md"]),
    ("utility", "Validate and create a Utility template", ["modules/utility-template-validator.md", "modules/template-generator.md"]),
    ("broadcast", "Plan a segmented, consent-safe WhatsApp broadcast", ["workflows/create-broadcast.md", "modules/broadcast-planner.md"]),
    ("campaign", "Build a complete A-L WhatsApp property campaign", ["workflows/property-campaign.md", "modules/campaign-planner.md"]),
    ("creative", "Create a property creative brief and image prompts", ["workflows/creative-production.md", "modules/creative-director.md"]),
    ("video", "Create a WhatsApp property video plan and script", ["workflows/video-production.md", "modules/video-director.md"]),
    ("followup", "Design a lead follow-up sequence", ["workflows/lead-followup.md", "modules/followup-sequences.md"]),
    ("automation", "Design a WhatsApp/CRM automation workflow", ["modules/automation-planner.md"]),
    ("flow", "Design a WhatsApp Flow (form) such as site visit booking", ["modules/flow-designer.md"]),
    ("setup", "Plan WhatsApp Business Platform / API setup", ["modules/api-setup-consultant.md"]),
    ("audit", "Audit a message or campaign for policy compliance and performance", ["workflows/campaign-audit.md", "modules/compliance-auditor.md"]),
]

def md(pattern):
    return sorted(str(p.relative_to(ROOT)).replace(os.sep, "/") for p in ROOT.glob(pattern))

def copy_skill(dest: Path):
    dest.mkdir(parents=True, exist_ok=True)
    for item in CONTENT:
        src = ROOT / item
        if src.is_dir():
            shutil.copytree(src, dest / item)
        else:
            shutil.copy2(src, dest / item)

def bundle(out: Path, files, header=""):
    out.parent.mkdir(parents=True, exist_ok=True)
    parts = [header] if header else []
    for f in files:
        parts.append(f"\n\n=== FILE: {f} ===\n\n" + (ROOT / f).read_text(encoding="utf-8"))
    out.write_text("".join(parts), encoding="utf-8")

def write_workflows(dest: Path, prefix: str, yaml_frontmatter: bool = True):
    dest.mkdir(parents=True, exist_ok=True)
    for cmd, desc, files in COMMANDS:
        reads = " ".join(f"`{prefix}/{f}`" for f in files)
        head = f"---\ndescription: {desc}\n---\n\n# /re-{cmd}\n\n" if yaml_frontmatter else f"# /re-{cmd}\n\n{desc}.\n\n"
        (dest / f"re-{cmd}.md").write_text(
            head +
            f"1. Read `{prefix}/SKILL.md` (router, core rules, quality gate).\n"
            f"2. Read: {reads}\n"
            "3. Apply them to the user's input (ask at most one question; otherwise use [PLACEHOLDERS]).\n"
            f"4. Run the quality gate in `{prefix}/core/quality-control.md` and deliver copy-ready output.\n",
            encoding="utf-8")

def zip_dir(src_parent: Path, folder: str, out: Path, exclude=()):
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted((src_parent / folder).rglob("*")):
            rel = p.relative_to(src_parent).as_posix()
            if any(rel.startswith(e) for e in exclude) or p.is_dir():
                continue
            z.write(p, rel)

def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    P = ROOT / "platforms"

    # Claude
    copy_skill(DIST / "claude" / NAME)
    zip_dir(DIST / "claude", NAME, DIST / "claude" / f"{NAME}.zip")

    # OpenAI: Codex skill + ChatGPT bundle
    copy_skill(DIST / "openai" / "codex" / NAME)
    shutil.copy2(P / "openai" / "AGENTS.md", DIST / "openai" / "codex" / "AGENTS.md")
    chat = DIST / "openai" / "chatgpt"
    chat.mkdir(parents=True)
    shutil.copy2(P / "openai" / "gpt-instructions.md", chat / "gpt-instructions.md")
    bundle(chat / "knowledge-1-core-and-modules.md", ["SKILL.md"] + md("core/*.md") + md("modules/*.md"))
    bundle(chat / "knowledge-2-references.md", md("references/*.md"))
    bundle(chat / "knowledge-3-templates-and-workflows.md", md("templates/*.md") + md("workflows/*.md"))

    # Cursor: native skill (+ legacy rule for older versions)
    copy_skill(DIST / "cursor" / ".cursor" / "skills" / NAME)
    legacy = DIST / "cursor" / "legacy-rule" / ".cursor" / "rules"
    legacy.mkdir(parents=True)
    shutil.copy2(P / "cursor" / f"{NAME}.mdc", legacy / f"{NAME}.mdc")

    # Windsurf / Devin Desktop: native skill + optional workflows (+ legacy rule)
    copy_skill(DIST / "windsurf" / ".windsurf" / "skills" / NAME)
    write_workflows(DIST / "windsurf" / ".windsurf" / "workflows", f".windsurf/skills/{NAME}", yaml_frontmatter=False)
    rules = DIST / "windsurf" / "legacy-rule" / ".windsurf" / "rules"
    rules.mkdir(parents=True)
    shutil.copy2(P / "windsurf" / "rule.md", rules / f"{NAME}.md")

    # Antigravity
    copy_skill(DIST / "antigravity" / ".agents" / "skills" / NAME)
    write_workflows(DIST / "antigravity" / ".agents" / "workflows", f".agents/skills/{NAME}")

    # Universal: full, lite, compact
    uni = DIST / "universal"
    head = ("# Real Estate WhatsApp Marketing Pro: {kind} system prompt (single file)\n"
            "# File paths mentioned below refer to the \"=== FILE: path ===\" sections in this document.\n"
            "# Files not included in this edition: say the feature needs the full edition.\n")
    bundle(uni / f"{NAME}.system-prompt.md",
           ["SKILL.md"] + md("core/*.md") + md("modules/*.md") + md("references/*.md") + md("templates/*.md") + md("workflows/*.md"),
           head.format(kind="FULL"))
    lite = ["SKILL.md"] + md("core/*.md") + [
        "modules/message-rewriter.md", "modules/message-shortener.md", "modules/copywriter.md",
        "modules/template-generator.md", "modules/utility-template-validator.md",
        "modules/followup-sequences.md", "modules/compliance-auditor.md",
        "references/template-categories.md", "workflows/rewrite-message.md", "workflows/create-template.md"]
    bundle(uni / f"{NAME}.lite-system-prompt.md", lite, head.format(kind="LITE (messages, templates, follow-ups, compliance)"))
    shutil.copy2(P / "openai" / "gpt-instructions.md", uni / "compact-prompt.md")

    for p in ["claude", "openai", "cursor", "windsurf", "antigravity", "universal"]:
        shutil.copy2(P / p / "README.md", DIST / p / f"INSTALL-{p}.md")

    # Release ZIP: ready-to-install dist + docs (in dist/, so it never lands in git)
    release = DIST / f"{NAME}-v{VERSION}.zip"
    with zipfile.ZipFile(release, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(ROOT.rglob("*")):
            rel = p.relative_to(ROOT).as_posix()
            if p.is_dir() or rel.startswith((".git/", "dist/" + release.name)) or "__pycache__" in rel:
                continue
            z.write(p, f"{NAME}/{rel}")
    sizes = {f.name: f.stat().st_size for f in uni.glob("*.md")}
    print(f"Built dist/ for v{VERSION}")
    for n, s in sorted(sizes.items()):
        print(f"  universal/{n}: {s/1024:.0f} KB (~{s//4000}k tokens)")
    print(f"  release: dist/{release.name} ({release.stat().st_size/1024:.0f} KB)")

if __name__ == "__main__":
    main()
