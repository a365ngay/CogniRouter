# Listing: Intent Compiler

- **Title:** Intent Compiler: Turn Vague Requests into Testable Work Contracts
- **Price:** Free
- **Category:** Productivity (secondary: Product Management, Code Quality)
- **Tags:** requirements, acceptance-criteria, prompt-engineering, planning, specification, assumptions, ai-agents, task-breakdown, clarification, definition-of-done
- **Works with:** Claude Code, Claude.ai, Codex CLI, Cursor, Gemini CLI, Copilot, OpenClaw, any agent that reads SKILL.md
- **Upload:** `dist/agensi/intent-compiler.zip` · **Logo:** `docs/assets/agensi/intent-compiler-logo.png`

## Short description (one line)

Turns a vague request into a work contract before the agent starts: atomic requirements with IDs, acceptance criteria a reviewer can check, disclosed assumptions, and only the questions that actually block the work.

## Long description

**Most bad AI output starts with a vague task.** Intent Compiler makes your agent pin down what "done" means before it writes a line, without burying you in questions.

**What you get every time**
- **Atomic requirements** with IDs, priority (must / should / could) and source (explicit or inferred), so nothing inferred is silently treated as something you asked for.
- **Acceptance criteria a reviewer can observe**, not a restatement of the task.
- **Assumptions and questions split by impact**: reversible choices are assumed and disclosed; only decisions that affect correctness, cost, security or irreversible actions are asked.
- **Structural check** (optional Python 3.10+ script, standard library only, Windows/macOS/Linux): flags must-haves without criteria, unconfirmed critical assumptions, unknown or circular dependencies, and open blocking questions.
- **Requirement IDs that carry through** to delivery and review (pairs with Proof of Work).

**Honest by design:** `READY_FOR_REVIEW` means structurally complete, not approved and not authorized to execute. Never demands a full spec for a small task, never re-asks what you already answered.

**Works in Vietnamese and English** and answers in your language. Part of the free AI SuperCore set with MindSync, Token Guardian, Loop Breaker and Scope Guardian; each skill works on its own.

## Try it

> Use Intent Compiler: turn "add password reset" into a development contract. List missing decisions, security constraints, acceptance criteria and what can safely be assumed.

> Before you start, compile this request into requirements and tell me only the questions that block you.
