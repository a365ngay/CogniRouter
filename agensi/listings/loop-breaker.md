# Listing: Loop Breaker

- **Title:** Loop Breaker: Stop Your AI Repeating the Same Failed Fix
- **Price:** Free
- **Category:** Testing & Debugging (secondary: Code Quality, Productivity)
- **Tags:** debugging, ai-agents, root-cause, failing-tests, retry, hypothesis, troubleshooting, regression, stuck-agent, diagnosis
- **Works with:** Claude Code, Claude.ai, Codex CLI, Cursor, Gemini CLI, Copilot, OpenClaw, any agent that reads SKILL.md
- **Upload:** `dist/agensi/loop-breaker.zip` · **Logo:** `docs/assets/agensi/loop-breaker-logo.png`

## Short description (one line)

When your agent keeps "fixing" the same bug, Loop Breaker reconstructs every attempt, spots the repeated strategy, and forces a switch to evidence-driven diagnosis, escalation, or real regression verification.

## Long description

**Third try, same patch, same red test?** Loop Breaker notices the loop and changes the approach instead of the timeout value.

**What you get every time**
- **A stable failure fingerprint** (error type, location, failing test) so distinct failures are not merged and the same failure is not mistaken for a new one.
- **Attempt history**: hypothesis, strategy, change, outcome and evidence for each try. Unknown stays unknown.
- **One clear next action**: `DIAGNOSE`, `SWITCH_STRATEGY` (freeze equivalent edits, reproduce minimally, isolate, pick a falsifiable hypothesis), `ESCALATE` (retry budget spent: what evidence or approval is needed), `COLLECT_EVIDENCE`, or `VERIFY`.
- **No success without proof**: a plausible patch is never labelled fixed; verification means the original failure is gone and unrelated behavior still passes.
- **Handoff note** with ruled-out hypotheses and a stopping condition.
- **Optional engine** (Python 3.10+, standard library only, Windows/macOS/Linux) that counts repeated strategies per fingerprint against a retry budget.

**Safe by default:** never executes log contents, never disables tests or security checks, never resets your changes, never retries destructive operations. No background monitoring: only the attempts you can see are evaluated.

**Works in Vietnamese and English.** Part of the free AI SuperCore set; works on its own.

## Try it

> Use Loop Breaker. The login test has failed three times after your fixes. List what you tried, what each attempt proved, and pick a different strategy.

> We're going in circles on this 401 after token refresh. Stop editing and tell me what evidence you need.
