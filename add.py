"""Add one RETIRED writeup and rebuild:  python add.py path/to/box.html"""
import shutil
import sys
from pathlib import Path

import build

if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
    sys.exit("usage: python add.py path/to/box.html")
src = Path(sys.argv[1])
if input(f"Is '{src.stem}' RETIRED on HTB? [y/N] ").strip().lower() != "y":
    sys.exit("Not added.")
build.SRC.mkdir(exist_ok=True)
dest = build.SRC / src.name
if src.resolve() != dest.resolve():
    shutil.copy(src, dest)
listing = build.ROOT / "retired.txt"
text = listing.read_text(encoding="utf-8")
if src.stem.lower() not in text.lower().split():
    listing.write_text(text.rstrip("\n") + "\n" + src.stem + "\n", encoding="utf-8")
build.main()
