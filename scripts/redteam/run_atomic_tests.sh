#!/usr/bin/env bash
set -euo pipefail

# Safe wrapper to run selected Atomic Red Team tests in a controlled lab.
# REQUIREMENTS:
# - Run only in an isolated test network
# - Set ENABLE_ATOMIC=1 to actually run tests
# - This script clones the atomic-red-team repo and runs examples via `atomic` if installed.

REPO_DIR="third_party/atomic-red-team"
ATOMIC_REPO="https://github.com/redcanaryco/atomic-red-team.git"

if [[ "${ENABLE_ATOMIC:-}" != "1" ]]; then
  echo "ENABLE_ATOMIC not set to 1 — dry-run mode. Set ENABLE_ATOMIC=1 to execute tests."
fi

mkdir -p third_party
if [[ ! -d "$REPO_DIR" ]]; then
  echo "Cloning Atomic Red Team..."
  git clone --depth 1 "$ATOMIC_REPO" "$REPO_DIR"
fi

USAGE="Usage: $0 <test-id> [--live]
Example: $0 T1003 --live
Set ENABLE_ATOMIC=1 and LAB_ENV=1 in environment to execute tests.
"

if [[ $# -lt 1 ]]; then
  echo "$USAGE"
  exit 1
fi

TEST_ID="$1"
LIVE=false
if [[ "${2:-}" == "--live" ]]; then
  LIVE=true
fi

echo "Selected test: $TEST_ID"

if [[ "$LIVE" == true && "${ENABLE_ATOMIC:-}" != "1" ]]; then
  echo "Refusing to run live test: ENABLE_ATOMIC is not 1. Aborting." >&2
  exit 2
fi

if [[ "$LIVE" == true && "${LAB_ENV:-}" != "1" ]]; then
  echo "Refusing to run live test: LAB_ENV is not set. Aborting." >&2
  exit 2
fi

# Determine the path to the atomic test
TEST_FILE=$(grep -R "id: $TEST_ID" -n "$REPO_DIR" | head -n1 | cut -d: -f1 || true)
if [[ -z "$TEST_FILE" ]]; then
  echo "Test ID $TEST_ID not found in atomic repo."
  exit 3
fi

echo "Found test file: $TEST_FILE"

if [[ "$LIVE" == false ]]; then
  echo "DRY RUN: Displaying test contents (no actions will be executed)."
  sed -n '1,200p' "$TEST_FILE" || true
  exit 0
fi

# Live execution (caller asserted ENABLE_ATOMIC=1 and LAB_ENV=1)
if ! command -v atomic >/dev/null 2>&1; then
  echo "The 'atomic' CLI is not installed. Install via pip: pip install atomic-red-team" >&2
  exit 4
fi

echo "Running atomic test $TEST_ID"
atomic run --id "$TEST_ID" --json || {
  echo "Atomic run returned non-zero exit code"
  exit 5
}

echo "Atomic test $TEST_ID completed"
