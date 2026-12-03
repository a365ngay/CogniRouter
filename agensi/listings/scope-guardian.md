# Listing: Scope Guardian

- **Title:** Scope Guardian: Catch Changes Outside the Agreed Scope
- **Price:** Free
- **Category:** Code Quality (secondary: Testing & Debugging, DevOps & Infrastructure)
- **Tags:** code-review, scope-creep, git-diff, refactoring, protected-files, change-control, ai-agents, safety, baseline, guardrails
- **Works with:** Claude Code, Claude.ai, Codex CLI, Cursor, Gemini CLI, Copilot, OpenClaw, any agent that reads SKILL.md
- **Upload:** `dist/agensi/scope-guardian.zip` · **Logo:** `docs/assets/agensi/scope-guardian-logo.png`

## Short description (one line)

Agree on what may change, snapshot the repo, then check every changed path: in scope, protected, or out of scope. Fix the requested thing without silently changing everything else.

## Long description

**Asked for a login fix, got a reformatted payment module?** Scope Guardian makes the agent state the allowed scope up front and prove afterwards that it stayed inside it.

**What you get every time**
- **A change contract**: objective, allowed path patterns, protected patterns (payments, migrations, `package.json`...) and exclusions. No blanket `**` unless you ask; an empty allowlist never means allow-all.
- **Baseline that respects your work**: pre-existing edits are recorded, never reset.
- **Path report** for every change: `IN_SCOPE`, `PROTECTED` (protect beats allow) or `OUT_OF_SCOPE`, from `git diff` or two content-hash snapshots.
- **Honest coverage**: ignored files, submodules, symlinks and oversized files are reported as not covered, and a clean path report still asks for a semantic diff review.
- **Optional scripts** (Python 3.10+, standard library only, Windows/macOS/Linux; Git only for the read-only snapshot helper).

**Read-only by design:** never runs `git reset`, `checkout` or `clean`, never installs hooks, never blocks writes or reverts your changes. It advises; you decide.

**Works in Vietnamese and English.** Part of the free AI SuperCore set; works on its own.

## Try it

> Use Scope Guardian: only update login and its tests. Capture a baseline, then after the edit flag anything outside src/auth/ and tests/auth/.

> Review this diff against the agreed scope and list protected or unexpected files.
