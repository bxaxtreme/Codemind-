
# CODEMIND

**Universal AI Coding Skill & Code Analysis Engine**

CODEMIND combines provider-neutral coding instructions with a local Python CLI that inspects projects, detects common languages and frameworks, reports structural and security signals, and suggests conservative code-quality improvements.

It does not require an AI API key, upload source code, or modify inspected projects.

## Status

This is an initial, usable implementation. Language detection covers common source extensions and selected project manifests. Framework detection is indicator-based and intentionally conservative. Optimization output is advisory, not an automatic semantic refactor. Agent adapters are instruction entry points; verify each agent's current import conventions before relying on native skill discovery.

## Features

- Progressive-disclosure skill at `skill/SKILL.md`.
- Project analysis, language/framework detection and structure inspection.
- Conservative duplicate-line and basic optimization signals.
- Context file selection with ignored directories, size limits and secret-file exclusions.
- Validation of project layout and common configuration issues.
- Read-only CLI commands: `analyze`, `structure`, `optimize`, `validate`, `version`.
- YAML rule configuration and pytest coverage.

## Requirements

- Python 3.10+
- PyYAML
- pytest for development/testing

## Install

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
.venv\Scripts\Activate.ps1

pip install -e ".[dev]"
```

Or install runtime dependencies with `pip install -r requirements.txt`.

## CLI

Run from the repository root or any target project:

```bash
codemind analyze .
codemind structure .
codemind optimize .
codemind validate .
codemind version
```

Use `--json` for machine-readable output:

```bash
codemind analyze . --json
```

All commands are read-only. CODEMIND does not execute project build scripts or tests automatically.

## Skill usage

Give your compatible coding agent the contents of `skill/SKILL.md` or install the relevant adapter entry point. The skill instructs the agent to load only task-relevant core, workflow, language and framework guides.

- Universal instructions: `adapters/universal/INSTRUCTIONS.md`
- Claude Code: `adapters/claude/CLAUDE.md`
- Cursor: `adapters/cursor/CODEMIND.md`
- GitHub Copilot: `adapters/copilot/copilot-instructions.md`
- ChatGPT: `adapters/chatgpt/USAGE.md`

Adapter files are lightweight pointers to the canonical skill. Agent product conventions can change; consult the agent's official documentation when installing.

## Architecture

- `skill/`: all AI coding instructions and templates.
- `src/codemind/`: Python implementation.
- `rules/`: YAML configuration.
- `adapters/`: provider-specific instruction entry points.
- `tests/`: automated tests.
- `examples/`: small sample projects for detection and validation.

## Safety

CODEMIND only reads project files. It skips common generated/vendor directories and likely secret files. It does not upload source code, run arbitrary commands, delete files, or rewrite source files. Treat analysis results as signals to review, not proof of correctness or security.

## Development

```bash
pip install -e ".[dev]"
pytest
```

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), and [CHANGELOG.md](CHANGELOG.md).
