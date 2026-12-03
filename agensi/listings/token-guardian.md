# Listing: Token Guardian

- **Title:** Token Guardian: Plan Your Context Budget Without Losing Evidence
- **Price:** Free
- **Category:** Productivity (secondary: Code Quality, Data & Analytics)
- **Tags:** context-window, tokens, cost, large-codebase, deduplication, prioritization, ai-agents, budget, long-tasks, efficiency
- **Works with:** Claude Code, Claude.ai, Codex CLI, Cursor, Gemini CLI, Copilot, OpenClaw, any agent that reads SKILL.md
- **Upload:** `dist/agensi/token-guardian.zip` · **Logo:** `docs/assets/agensi/token-guardian-logo.png`

## Short description (one line)

Spend context where it matters: rank what the agent must read, keep required evidence even over budget, defer the rest, skip exact duplicates safely, and report only savings you actually measured.

## Long description

**Big repo, long task, context running out?** Token Guardian makes the agent plan what to read instead of reading everything, without trimming the parts that keep it correct.

**What you get every time**
- **A ranked reading plan**: each candidate (file range, log, doc) with an ID, size, priority and a required flag. Required items always stay in.
- **Budget in explicit units**: bytes as a planning proxy, or tokens only when you supply counts (estimated vs. measured is labelled).
- **Overflow you can see**: if required items exceed the budget, it says so and proposes phases instead of silently dropping evidence.
- **Safe deduplication**: exact SHA-256 duplicates are read once only when their role and provenance are interchangeable, never by filename.
- **Honest numbers**: planned difference is not "savings"; billing or rate-limit savings are never claimed without a controlled measurement.
- **Optional planner** (Python 3.10+, standard library only, Windows/macOS/Linux).

**Never cuts** safety instructions, acceptance criteria, tests or source citations to save space. No network, no access to hidden quotas.

**Works in Vietnamese and English.** Part of the free AI SuperCore set; works on its own.

## Try it

> Use Token Guardian: plan which files and logs to read for this auth bug within about 20k tokens. Keep required evidence and tell me what you deferred.

> This repo is large. Before reading anything, give me a context plan with priorities.
