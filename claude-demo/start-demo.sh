#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
if ! command -v python3 >/dev/null 2>&1; then
  echo 'Python 3.9 or later is needed for the output and review checks.' >&2
  exit 1
fi
python3 scripts/demo.py check
if ! command -v claude >/dev/null 2>&1; then
  echo 'Install Claude Code first: https://code.claude.com/docs/en/quickstart' >&2
  exit 1
fi
if ! claude auth status --text; then
  echo 'Sign in with: claude auth login. Then run this launcher again.' >&2
  exit 1
fi
exec claude --strict-mcp-config --mcp-config .claude/mcp-empty.json "$@"
