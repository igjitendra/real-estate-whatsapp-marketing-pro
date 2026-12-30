# Universal adapter (any LLM or agent)

Three ways to use it, from richest to simplest:

1. **Skill folder:** if your agent understands Agent Skills (`SKILL.md` + files; the open spec at agentskills.io, used by Claude, Codex, Antigravity, Cursor and others), use the package root as-is.
2. **Full system prompt:** `dist/universal/real-estate-whatsapp-marketing-pro.system-prompt.md` has every core, module, reference, template and workflow file concatenated with file markers (about 30k tokens). **Lite:** `...lite-system-prompt.md` (about 11k tokens) covers messages, templates, follow-ups and compliance, for smaller models. Paste it as the system prompt in any model with a large enough context (Gemini, Llama, Mistral, DeepSeek, Qwen, local models via Ollama/LM Studio, n8n AI Agent node, Flowise, Dify…).
3. **Compact prompt:** `gpt-instructions.md` (about 5.6k characters) for small-context models or prompt boxes with limits. Upload the knowledge files if the tool supports retrieval.

When used as a single prompt, the file paths mentioned inside refer to the `=== FILE: path ===` sections in the same prompt.
