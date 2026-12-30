# OpenAI adapter

OpenAI products use different mechanisms. Pick the one that matches yours. **ChatGPT does not install SKILL.md folders natively.** Use the Custom GPT method below.

## A. Codex (CLI / IDE / app): native Agent Skills
Codex reads `SKILL.md` skill folders.
- User-wide: copy `dist/openai/codex/real-estate-whatsapp-marketing-pro/` to `~/.codex/skills/`
- Per repo: copy it to `<repo>/.agents/skills/` (older docs: `.codex/skills/`)
- Restart Codex if the skill doesn't appear. Optional: also drop `AGENTS.md` (in this folder) into the repo root.

## B. ChatGPT Custom GPT (or a ChatGPT Project)
1. ChatGPT → Explore GPTs → Create → Configure.
2. **Instructions:** paste the contents of `dist/openai/chatgpt/gpt-instructions.md` (fits the 8,000-character instructions box).
3. **Knowledge:** upload the 3 files `dist/openai/chatgpt/knowledge-*.md`.
4. Capabilities: turn on Image generation if you want it to draft illustrative visuals. Web search is optional (useful for checking current Meta policy pages).
5. Conversation starters: "/rewrite [paste message]", "Create a utility template for site visit confirmation", "Plan a broadcast for my new 3 BHK listing", "/audit this message".
For a ChatGPT **Project**, paste the instructions into Project instructions and upload the same knowledge files.

## C. OpenAI API / Agents SDK
Use `dist/universal/real-estate-whatsapp-marketing-pro.system-prompt.md` as the system/developer message (about 30k tokens), or `gpt-instructions.md` + file search over the knowledge files for a lighter prompt.

Docs: https://developers.openai.com/codex/skills · https://help.openai.com (Creating a GPT)
