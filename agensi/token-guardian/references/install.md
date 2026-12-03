# Installation and operation — Token Guardian

The skill is a plain `SKILL.md` folder (Markdown + one optional standard-library Python script), so it works on Windows, macOS and Linux and in any host that reads Agent Skills. Keep the folder name `token-guardian/` equal to the `name:` in `SKILL.md`.

## Where to put the folder

| Host | Project scope | Personal scope |
|---|---|---|
| Claude Code | `.claude/skills/token-guardian/` | `~/.claude/skills/token-guardian/` (Windows: `%USERPROFILE%\.claude\skills\token-guardian\`) |
| Codex CLI | `.codex/skills/token-guardian/` | `~/.codex/skills/token-guardian/` |
| Gemini CLI, Copilot, Cursor, OpenClaw and other hosts | the host's documented skills folder, or the shared `.agents/skills/` | `~/.agents/skills/token-guardian/` where the host reads it |
| Claude.ai / Claude Desktop | Customize > Skills > upload the ZIP that contains the single `token-guardian/` folder, then enable it | — |

If a host does not support skills, paste `SKILL.md` and the relevant `references/` file into the conversation. Availability and paths change between host versions; check the host's current docs.

## Python command per OS

The script is optional; the skill still works manually when Python is missing (it then labels script checks NOT RUN).

| OS | Run the engine | Run the tests |
|---|---|---|
| macOS / Linux | `python3 scripts/engine.py examples/demo-input.json` | `python3 -m unittest discover -s tests -v` |
| Windows (PowerShell / cmd) | `py -3 scripts/engine.py examples/demo-input.json` or `python ...` | `py -3 -m unittest discover -s tests -v` |

Run commands from the skill folder (paths are relative to it). Python 3.10+ is required, standard library only, no network. Input is UTF-8 JSON with or without a BOM, so files saved by PowerShell (`Out-File`, `Set-Content -Encoding utf8`) or Notepad work as-is; output is always UTF-8 JSON, even on a Windows console with a legacy code page. Pass `-` instead of a file to read from stdin.

## Byte counts across OSes

In `bytes` mode, the same text file can be larger on Windows when Git converts line endings to CRLF. Measure sizes on the machine that will read the files, or use caller-supplied token counts.

## Safety

Advisory only: the script reads the JSON you give it and prints a result. It does not monitor conversations, install hooks, write files, call the network or grant permission to act.

## License

Published free under the MIT License.
