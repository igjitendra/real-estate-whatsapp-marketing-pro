#!/usr/bin/env bash
# Builds platform packages into dist/ from the shared core. Requires: bash, zip.
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT="$(pwd)"
NAME="real-estate-whatsapp-marketing-pro"
VERSION="$(sed -n 's/^  version: //p' SKILL.md | head -1)"
DIST="$ROOT/dist"
CONTENT=(SKILL.md LICENSE core modules references templates workflows)

rm -rf "$DIST"; mkdir -p "$DIST"

copy_skill() { mkdir -p "$1"; for f in "${CONTENT[@]}"; do cp -R "$f" "$1/"; done; }

# Workflow shortcuts for Windsurf / Antigravity: command|description|files
COMMANDS=(
"rewrite|Rewrite a pasted property message into professional WhatsApp versions|workflows/rewrite-message.md modules/message-rewriter.md"
"short|Shorten a property message without losing key facts|modules/message-shortener.md"
"template|Create a WhatsApp Business Platform template spec|workflows/create-template.md modules/template-generator.md"
"utility|Validate and create a Utility template|modules/utility-template-validator.md modules/template-generator.md"
"broadcast|Plan a segmented, consent-safe WhatsApp broadcast|workflows/create-broadcast.md modules/broadcast-planner.md"
"campaign|Build a complete A-L WhatsApp property campaign|workflows/property-campaign.md modules/campaign-planner.md"
"creative|Create a property creative brief and image prompts|workflows/creative-production.md modules/creative-director.md"
"video|Create a WhatsApp property video plan and script|workflows/video-production.md modules/video-director.md"
"followup|Design a lead follow-up sequence|workflows/lead-followup.md modules/followup-sequences.md"
"automation|Design a WhatsApp/CRM automation workflow|modules/automation-planner.md"
"setup|Plan WhatsApp Business Platform / API setup|modules/api-setup-consultant.md"
"audit|Audit a message or campaign for policy compliance and performance|workflows/campaign-audit.md modules/compliance-auditor.md"
)
write_workflows() { # $1=dir $2=skill path prefix
  mkdir -p "$1"
  for c in "${COMMANDS[@]}"; do
    IFS='|' read -r cmd desc files <<<"$c"
    {
      printf -- '---\ndescription: %s\n---\n\n' "$desc"
      printf '# /re-%s\n\n1. Read `%s/SKILL.md` (router, core rules, quality gate).\n2. Read:' "$cmd" "$2"
      for f in $files; do printf ' `%s/%s`' "$2" "$f"; done
      printf '\n3. Apply them to the user'"'"'s input (ask at most one question; otherwise use [PLACEHOLDERS]).\n4. Run the quality gate in `%s/core/quality-control.md` and deliver copy-ready output.\n' "$2"
    } > "$1/re-$cmd.md"
  done
}

# Claude
copy_skill "$DIST/claude/$NAME"
(cd "$DIST/claude" && zip -qr "$NAME.zip" "$NAME")

# OpenAI: Codex skill + ChatGPT bundle
copy_skill "$DIST/openai/codex/$NAME"
cp platforms/openai/AGENTS.md "$DIST/openai/codex/"
mkdir -p "$DIST/openai/chatgpt"
cp platforms/openai/gpt-instructions.md "$DIST/openai/chatgpt/"
bundle() { out="$1"; shift; : > "$out"; for f in "$@"; do printf '\n\n=== FILE: %s ===\n\n' "$f" >> "$out"; cat "$f" >> "$out"; done; }
bundle "$DIST/openai/chatgpt/knowledge-1-core-and-modules.md" SKILL.md core/*.md modules/*.md
bundle "$DIST/openai/chatgpt/knowledge-2-references.md" references/*.md
bundle "$DIST/openai/chatgpt/knowledge-3-templates-and-workflows.md" templates/*.md workflows/*.md

# Cursor
mkdir -p "$DIST/cursor/.cursor/rules"
cp platforms/cursor/$NAME.mdc "$DIST/cursor/.cursor/rules/"
copy_skill "$DIST/cursor/$NAME"

# Windsurf
mkdir -p "$DIST/windsurf/.windsurf/rules"
cp platforms/windsurf/rule.md "$DIST/windsurf/.windsurf/rules/$NAME.md"
write_workflows "$DIST/windsurf/.windsurf/workflows" "$NAME"
copy_skill "$DIST/windsurf/$NAME"

# Antigravity
copy_skill "$DIST/antigravity/.agents/skills/$NAME"
write_workflows "$DIST/antigravity/.agents/workflows" ".agents/skills/$NAME"

# Universal
mkdir -p "$DIST/universal"
bundle "$DIST/universal/$NAME.system-prompt.md" SKILL.md core/*.md modules/*.md references/*.md templates/*.md workflows/*.md
sed -i '1i # Real Estate WhatsApp Marketing Pro: full system prompt (single file)\n# File paths mentioned below refer to the "=== FILE: path ===" sections in this document.' "$DIST/universal/$NAME.system-prompt.md"
cp platforms/openai/gpt-instructions.md "$DIST/universal/compact-prompt.md"

# Copy adapter READMEs
for p in claude openai cursor windsurf antigravity universal; do cp "platforms/$p/README.md" "$DIST/$p/INSTALL-$p.md"; done

# Distributable ZIP (source + dist)
OUT="$ROOT/../${NAME}-v${VERSION}.zip"
rm -f "$OUT"
(cd "$ROOT/.." && zip -qr "$OUT" "$NAME" -x "$NAME/.git/*")
echo "Built dist/ and $(basename "$OUT")"
