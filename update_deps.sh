#! /bin/sh

# Run after changing dependencies - adding new files, linking new external
# libraries, etc.

echo "==> Updating BUILD files"
bazel run //:gazelle

echo "==> Generating compile_commands.json for clangd"
tools/compile_commands.py
