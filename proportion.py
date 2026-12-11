#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    parts = line.split()
    alice_part = parts[0]
    total_lines = int(parts[1])

    chapter_name, alice_str = alice_part.split(":")
    alice_lines = int(alice_str)

    proportion = alice_lines / total_lines if total_lines > 0 else 0.0
    print(f"{chapter_name}: {proportion:.4f}")
