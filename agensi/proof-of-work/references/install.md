# Installation and operation

## Claude Web / Cowork
If custom Skills are enabled on your account/workspace, use the Skills management area (typically Customize > Skills), choose create/upload skill, and upload the ZIP containing the single `proof-of-work/` directory. Enable the skill. Ask explicitly for Proof of Work and attach the baseline and deliverables. Availability and UI can vary. Do not assume access to local files or code execution.

## Python command
The checker is optional. Use `python3` on macOS/Linux and `python` or `py` on Windows (Python 3.9+). Keep evidence files byte-identical (do not let git or an editor convert line endings) or SHA-256 checks will report a mismatch.

## Claude Code
Extract the folder under `.claude/skills/` for project use or `~/.claude/skills/` for personal use, preserving `proof-of-work/SKILL.md`. Start a session with permission to read the relevant artifacts, and invoke by name. Use approved paths only.

## Other Agent Skills hosts (Codex CLI, Cursor, Gemini CLI, Copilot, OpenClaw, ...)
The skill is plain SKILL.md + Markdown + one optional standard-library Python script, so it runs on Windows, macOS and Linux. Copy the folder to the host's documented skill location (for example `~/.codex/skills/` for Codex CLI, or the shared `~/.agents/skills/` where the host reads it). If skills are unsupported, provide SKILL.md plus relevant references manually. Python checker is optional; availability of file-reading and execution tools varies. This MVP has not been end-to-end tested in any AI host.

## Packaging
ZIP the folder itself, not the contents alone. Exclude cache, secrets, unrelated deliverables and build files. No external dependencies are required by the checker. Published free under the MIT License.
