#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_SCRIPT="$SCRIPT_DIR/codex_setup_audit.py"

WORKSPACE="$(pwd)"
CODEX_HOME_ARG="${CODEX_HOME:-$HOME/.codex}"
CODEX_BIN_ARG=""
EXTRA_ARGS=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --workspace)
      WORKSPACE="$2"
      shift 2
      ;;
    --codex-home)
      CODEX_HOME_ARG="$2"
      shift 2
      ;;
    --codex-bin)
      CODEX_BIN_ARG="$2"
      shift 2
      ;;
    --generate|--write)
      EXTRA_ARGS+=("$1")
      shift
      ;;
    *)
      echo "Unknown argument: $1" >&2
      exit 2
      ;;
  esac
done

if command -v python3 >/dev/null 2>&1; then
  PY=python3
elif command -v python >/dev/null 2>&1; then
  PY=python
else
  echo "Python is required but was not found." >&2
  exit 1
fi

CMD=("$PY" "$PYTHON_SCRIPT" "--workspace" "$WORKSPACE" "--codex-home" "$CODEX_HOME_ARG")
if [[ -n "$CODEX_BIN_ARG" ]]; then
  CMD+=("--codex-bin" "$CODEX_BIN_ARG")
fi
CMD+=("${EXTRA_ARGS[@]}")

exec "${CMD[@]}"
