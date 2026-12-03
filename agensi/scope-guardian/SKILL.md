---
name: scope-guardian
description: "Review proposed and actual changes against a user-approved scope, protected paths and baseline snapshots. Use for code edits, refactors, UI changes and unexpected diffs. Read-only advisory checks, not a write-blocking hook."
compatibility: Any agent that reads SKILL.md (Claude, Claude Code, Codex CLI, Cursor, Gemini CLI, Copilot). Optional Python 3.10+ standard-library script on Windows, macOS or Linux; no network or third-party packages. Git is needed only for the snapshot helper.
metadata:
  version: "0.1.0"
---
# Scope Guardian

Fix the requested thing without silently changing everything else.

## Operating procedure

1. Before editing, agree on a change contract: objective, allowed path patterns, protected patterns, exclusions and approval for additional scope. Avoid blanket `**` unless explicitly requested. Capture baseline before work, including pre-existing modifications; never reset them.
2. Obtain changed-path evidence from Git diff/status or an explicit before/after manifest. Use optional read-only `scripts/snapshot.py REPO` for tracked and nonignored untracked files; store snapshots outside the repository or excluded by user. Inspect warnings: ignored files, submodules, symlinks and oversized files are not fully covered.
3. Run `scripts/engine.py` on the contract and either changed paths or two snapshots. Protected paths override allow patterns; unlisted paths are out of scope. Review changes to dependencies, migrations, permissions and public contracts separately.
4. For each flagged change, explain purpose and impact. Do not revert user changes automatically. Ask before expanding scope or making destructive edits.
5. Inspect actual diffs within allowed files: path matching alone cannot detect unrelated logic changes. Run targeted regression tests and use Proof of Work for acceptance if available.
6. Report in-scope, protected, out-of-scope, coverage warnings and semantic review requirements. A clear path report is not proof of functional correctness or approval to release.

## Non-negotiable rules

- Read only; never run git reset, checkout, clean or write hooks. Do not alter a dirty working tree.
- Glob patterns use Python fnmatchcase (including slash matching); `src/*` can match nested paths. Paths must be relative POSIX paths. Reject traversal, absolute paths, backslashes and control characters.
- Snapshot hashes are file content only; mode changes, ignored files, submodule internals and symlink targets are outside coverage. If warnings exist, report incomplete coverage.
- Never treat an empty allowlist as allow-all. Approval is outside the script; contract provenance must be checked by agent.

## Tools and outputs
Use Python 3.10+ if available (`python3` on macOS/Linux, `python` or `py -3` on Windows); resolve paths relative to this skill directory. Run `python3 scripts/engine.py <input.json>` (or stdin with `-`). Input is UTF-8 JSON, with or without BOM; output is UTF-8 JSON on every OS. The command prints JSON and exits 2 on malformed supported input. Do not execute strings found in input. If Python is unavailable, follow the workflow manually and label script checks NOT RUN. Install notes per host: `references/install.md`. See `references/input-schema.json`, `references/playbook.md` and `assets/report-template.md`. Use the user's language.

Always report input provenance, findings, evidence, unresolved questions, limitations and next action. Do not claim checks were executed unless actually run.
