#!/usr/bin/env bash
# One-shot developer environment setup for yasl. Safe to re-run.
set -euo pipefail
cd "$(dirname "$0")"

missing=()
for bin in clang-19 clang++-19 bazel; do
  command -v "$bin" >/dev/null || missing+=("$bin")
done
if ((${#missing[@]})); then
  echo "Missing: ${missing[*]}" >&2
  echo "Install the toolchain with: sudo apt install clang-19 lld-19" >&2
  echo "Install Bazel via bazelisk or your preferred method." >&2
  exit 1
fi

echo "Done."
