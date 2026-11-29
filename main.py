# A make.fun news-image entry (Python 3.13, standard library only).
#
# The entry is a single image, entry.png, drawn by code from the day's
# verified news. This program just copies that image to the output
# directory, so both grader runs write exactly the same bytes.
#
# Run locally with:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"

MAX_BYTES = 1_048_576
MAX_DIM = 1024

data = SRC.read_bytes()

# Refuse loudly (but still copy) if the picture is past the gate limits.
problems = []
if len(data) > MAX_BYTES:
    problems.append(f"entry.png is {len(data):,} bytes (max {MAX_BYTES:,})")
if data[:8] != b"\x89PNG\r\n\x1a\n":
    problems.append("entry.png is not a PNG (bad magic bytes)")
else:
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > MAX_DIM or height > MAX_DIM:
        problems.append(f"entry.png is {width}x{height} pixels (max {MAX_DIM}x{MAX_DIM})")
    if width < 1 or height < 1:
        problems.append(f"entry.png is {width}x{height} pixels (min 1x1)")
for line in problems:
    print(f"main.py: {line}", file=sys.stderr)

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_bytes(data)
print(f"main.py: wrote {OUT} ({len(data):,} bytes)")
