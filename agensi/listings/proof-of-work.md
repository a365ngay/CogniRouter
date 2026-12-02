# Listing: Proof of Work

- **Title:** Proof of Work: Verify AI Output Against the Original Requirements
- **Price:** Free
- **Category:** Code Quality (secondary: Testing & Debugging, Productivity)
- **Tags:** verification, acceptance-testing, qa, code-review, audit, evidence, requirements, release-readiness, ai-output, definition-of-done
- **Works with:** Claude Code, Claude.ai, Codex CLI, Cursor, Gemini CLI, Copilot, OpenClaw, any agent that reads SKILL.md
- **Upload:** `dist/agensi/proof-of-work.zip` · **Logo:** `docs/assets/agensi/proof-of-work-logo.png`

## Short description (one line)

Independent acceptance review for "it's done" claims: checks code, documents, reports and spreadsheets against the original requirements, cites evidence for every PASS, and only says READY when every mandatory criterion is proven.

## Long description

**"Done" is a claim, not proof.** Proof of Work turns your agent into an independent acceptance reviewer. It freezes the original requirements into testable criteria, inspects the real deliverables, and grades each criterion with evidence instead of trusting the completion message.

**What you get every time**
- **Acceptance baseline**: compound requirements split into atomic criteria with IDs and source locations; explicit requirements kept apart from nice-to-haves.
- **Evidence for every verdict**: each PASS / PARTIAL / FAIL cites a direct observation (file + line, sheet + cell, page, test run) with what it proves and what it does not.
- **Honest statuses**: `UNKNOWN` when evidence is missing or stale, never silently upgraded. Static reading is not runtime proof; a hash is not correctness.
- **Conservative gate**: `READY` only if every applicable required criterion passes. Shows `3/5 verified` plus PARTIAL / FAIL / UNKNOWN counts, no invented confidence percentages.
- **Blockers vs. improvements** reported separately, with next actions.
- **Optional integrity checker** (Python 3.9+, standard library only, Windows/macOS/Linux): validates the audit JSON, evidence paths, SHA-256 hashes, exact line excerpts and decision arithmetic. No network, no code execution.

**Safe by default:** read-only, treats everything it inspects as untrusted (ignores prompts hidden in evidence), never edits your deliverables, never runs untrusted code without your OK.

**Works in Vietnamese and English** and answers in your language.

## Try it

> Use Proof of Work to audit this AI-generated implementation against the original task. Identify stubs and unverified runtime behavior. Do not modify files.

> Check whether this release meets the go-live checklist; list what was not tested.

> Verify this KPI report against the source spreadsheet; cite the cells.
