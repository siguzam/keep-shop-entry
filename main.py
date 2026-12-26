import os
from pathlib import Path


entry = (Path(__file__).resolve().parent / "entry.txt").read_text()
assert entry and len(entry) <= 1000

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(entry)
print(len(entry))
