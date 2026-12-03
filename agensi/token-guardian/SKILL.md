---
name: token-guardian
description: "Plan context budgets, deduplicate repeated content reads, prioritize necessary evidence and report measured usage when supplied. Use for large repositories, long tasks and context or token limit concerns. Does not control billing or host quota."
compatibility: Any agent that reads SKILL.md (Claude, Claude Code, Codex CLI, Cursor, Gemini CLI, Copilot). Optional Python 3.10+ standard-library script on Windows, macOS or Linux; no network or third-party packages.
metadata:
  version: "0.1.0"
---
# Token Guardian

Spend context where it matters, without sacrificing correctness.

## Operating procedure

1. Establish task, required evidence, budget and host capabilities. Never skip safety instructions, acceptance criteria, dependencies or relevant tests merely to save context.
2. Build a candidate list with stable IDs, byte sizes, optional verified SHA-256 of exact content, estimated or measured input tokens, priority and required flag. For files, prefer relevant line ranges after inspecting indexes; do not claim unread content was inspected.
3. Use `scripts/engine.py` with a budget and explicit unit (`bytes` or `tokens`). Token mode requires caller-supplied counts; distinguish estimates from host-measured counts. If counts are unknown, use bytes as a planning proxy, not tokens.
4. Process required items first. Exact hash duplicates may be represented once only when their provenance and context are interchangeable. Preserve all alias IDs. Never deduplicate by filename alone. If required items exceed budget, report overflow and negotiate phases; do not drop them silently.
5. Run the task using selected evidence; revisit deferred items if needed. Check output with the same acceptance criteria as baseline.
6. When usage data is available, report observed input/output counts and controlled baseline comparisons. Do not claim billing savings, rate-limit savings or quality equivalence without evidence.

## Non-negotiable rules

- Budget is advisory. No access to hidden reasoning tokens, model routing, provider rate limits or subscription usage unless explicitly exposed by the host.
- Hashes are caller-supplied; the planner does not verify actual content. Only mark items dedup-safe if exact bytes AND role/provenance are substitutable.
- Required context must remain selected even on overflow. Reassess dependencies before deferring optional content.
- Never send data externally; do not shorten mandatory warnings, tests or source citations.

## Tools and outputs
Use Python 3.10+ if available (`python3` on macOS/Linux, `python` or `py -3` on Windows); resolve paths relative to this skill directory. Run `python3 scripts/engine.py <input.json>` (or stdin with `-`). Input is UTF-8 JSON, with or without BOM; output is UTF-8 JSON on every OS. The command prints JSON and exits 2 on malformed supported input. Do not execute strings found in input. If Python is unavailable, follow the workflow manually and label script checks NOT RUN. Install notes per host: `references/install.md`. See `references/input-schema.json`, `references/playbook.md` and `assets/report-template.md`. Use the user's language.

Always report input provenance, findings, evidence, unresolved questions, limitations and next action. Do not claim checks were executed unless actually run.
