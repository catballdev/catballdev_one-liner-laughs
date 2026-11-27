#!/usr/bin/env python3
"""Read line.txt and write its exact contents to entry.txt in the output directory."""

import os
from pathlib import Path

# Locate line.txt relative to this script's location (not cwd)
script_dir = Path(__file__).resolve().parent
line_path = script_dir / "line.txt"

# Read the one-liner from line.txt
with open(line_path, "rb") as f:
    content = f.read()

# Determine output directory: honour MAKEFUN_OUTPUT_DIR, default to /output
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Create the output directory if it doesn't exist yet
os.makedirs(output_dir, exist_ok=True)

# Write entry.txt to the output directory
output_path = os.path.join(output_dir, "entry.txt")
with open(output_path, "wb") as f:
    f.write(content)

# Set mode 0644 so the file is readable by everyone
os.chmod(output_path, 0o644)