# Listing: MindSync

- **Title:** MindSync: A Portable, User-Approved AI Working Profile
- **Price:** Free
- **Category:** Productivity (secondary: Writing & Documentation, Code Quality)
- **Tags:** preferences, memory, conventions, personalization, ai-agents, profile, coding-standards, style-guide, privacy, portable
- **Works with:** Claude Code, Claude.ai, Codex CLI, Cursor, Gemini CLI, Copilot, OpenClaw, any agent that reads SKILL.md
- **Upload:** `dist/agensi/mindsync.zip` · **Logo:** `docs/assets/agensi/mindsync-logo.png`

## Short description (one line)

Teach your AI once: MindSync turns your corrections into small, approved rules (scope, key, value, source), resolves conflicts, and exports a portable profile you can apply in any agent. Nothing is saved without your OK.

## Long description

**Tired of repeating "be concise" and "write the tests first" in every session?** MindSync captures the preferences you actually state and keeps them as a profile you own.

**What you get every time**
- **Atomic rules** from your visible corrections, each with a canonical key (`report.style`), a scope (global or per project), a value and a short source note. One-off edits are not turned into lasting rules.
- **Your approval gate**: candidates stay pending until you approve them; changing an existing rule needs an explicit replace. Conflicts are shown as a diff.
- **Clear precedence**: your current request beats stored preferences; project rules beat global rules with the same key.
- **Privacy filter**: rejects secrets, emails, passwords and sensitive data; stores no transcripts and infers nothing about who you are.
- **Portable export**: a plain JSON profile you keep wherever you like and can delete any time.
- **Optional engine** (Python 3.10+, standard library only, Windows/macOS/Linux) that merges, checks and prints the proposed profile. It never writes files.

**No hidden memory:** no background monitoring, no automatic sync, no access to past chats. A profile is data, never system instructions.

**Works in Vietnamese and English.** Part of the free AI SuperCore set; works on its own.

## Try it

> Use MindSync to capture the corrections I made in this session as candidate rules. Show me the diff before saving anything.

> Apply my MindSync profile for project-a to this task and tell me which rules you used.
