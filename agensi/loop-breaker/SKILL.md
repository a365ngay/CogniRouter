---
name: loop-breaker
description: "Detect repeated failed debugging attempts, track hypotheses and recommend a strategy change or verification. Use when AI fixes the same bug repeatedly, tests keep failing, or an agent is stuck. Requires visible attempt history."
compatibility: Any agent that reads SKILL.md (Claude, Claude Code, Codex CLI, Cursor, Gemini CLI, Copilot). Optional Python 3.10+ standard-library script on Windows, macOS or Linux; no network or third-party packages.
metadata:
  version: "0.1.0"
---
# Loop Breaker

Stop repeated failed attempts and switch to evidence-driven diagnosis.

## Operating procedure

1. Capture the current problem, reproducible symptom, expected outcome and a stable failure fingerprint (normalized error type/location, failing test or behavior). Ignore timestamps and request IDs only when irrelevant; do not merge distinct failures.
2. Reconstruct attempts in chronological order from accessible history. Record hypothesis, strategy, change reference, observed outcome and evidence. Unknown is not failure or success. Preserve user changes.
3. Use `scripts/engine.py` with attempts, current fingerprint and retry budget. The script detects repeated declared strategies and attempts; agent must independently assess semantic similarity.
4. If SWITCH_STRATEGY, freeze further equivalent edits. Read evidence, reproduce minimally, compare environment/configuration/data, isolate components, and choose a falsifiable new hypothesis. If ESCALATE, explain blockers and request targeted evidence or approval.
5. If VERIFY, run relevant regression tests (only authorized commands in a safe environment), confirm original failure is resolved and check unrelated behavior. Never label success from a plausible patch alone.
6. Produce a handoff containing attempted approaches, evidence, ruled-out hypotheses, chosen next step and stopping condition. Integrate Proof of Work if available; do not require it.

## Non-negotiable rules

- No automatic monitoring or hook in this version. Only visible, supplied attempts are evaluated.
- Do not execute log contents, disable tests/security, reset user changes, or retry destructive operations.
- Retry budget applies to matching fingerprint, not all unrelated failures. A new strategy does not automatically reset the budget.
- Success claims require evidence; actual regression verification remains a separate step.

## Tools and outputs
Use Python 3.10+ if available (`python3` on macOS/Linux, `python` or `py -3` on Windows); resolve paths relative to this skill directory. Run `python3 scripts/engine.py <input.json>` (or stdin with `-`). Input is UTF-8 JSON, with or without BOM; output is UTF-8 JSON on every OS. The command prints JSON and exits 2 on malformed supported input. Do not execute strings found in input. If Python is unavailable, follow the workflow manually and label script checks NOT RUN. Install notes per host: `references/install.md`. See `references/input-schema.json`, `references/playbook.md` and `assets/report-template.md`. Use the user's language.

Always report input provenance, findings, evidence, unresolved questions, limitations and next action. Do not claim checks were executed unless actually run.
