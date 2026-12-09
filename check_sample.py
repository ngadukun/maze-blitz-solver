#!/usr/bin/env python3
"""Check main.py against the public sample: expected stdout lines 8, -1."""

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "main.py"],
    stdin=open("sample.txt", "rb"),
    capture_output=True,
)
lines = result.stdout.decode().split()
assert result.returncode == 0, f"main.py exited {result.returncode}: {result.stderr!r}"
assert lines == ["8", "-1"], f"expected ['8', '-1'], got {lines}"
print("sample OK: 8, -1")
