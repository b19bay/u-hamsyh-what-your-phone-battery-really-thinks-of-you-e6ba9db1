import os
from pathlib import Path

LINE = "3% left: I lit 9 keyholes, powered 3 strangers' laptops, corrected your 'shortcut' 14 times; applications reopen at 100%."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
(output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
