#!/usr/bin/env python3
"""Generate compile_commands.json for clangd from Bazel's aquery.

Usage: tools/compile_commands.py [bazel target pattern, default //...]

Entries use the Bazel execroot as `directory`, so the relative
`external/<repo>/...` include paths resolve and clangd can jump into
dependencies (abseil, protobuf, ...). Generated headers (e.g. .pb.h) must
exist, so this builds the targets' generated sources first.
"""
import json
import subprocess
import sys

target = sys.argv[1] if len(sys.argv) > 1 else "//..."


def bazel(*args):
    return subprocess.run(["bazel", *args], check=True, capture_output=True, text=True).stdout


execroot = bazel("info", "execution_root").strip()
query = f'mnemonic("CppCompile", deps({target}))'
data = json.loads(bazel("aquery", query, "--output=jsonproto", "--include_artifacts=false"))

entries = []
for action in data.get("actions", []):
    args = action["arguments"]
    if "-c" not in args:
        continue
    src = args[args.index("-c") + 1]
    entries.append({"directory": execroot, "file": src, "arguments": args})

with open("compile_commands.json", "w") as f:
    json.dump(entries, f, indent=1)
print(f"wrote {len(entries)} entries", file=sys.stderr)

# Generated sources (.pb.h etc.) only exist once built.
subprocess.run(["bazel", "build", "--keep_going", "--output_groups=compilation_prerequisites_INTERNAL_", target])
