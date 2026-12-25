"""Refresh the offline code samples after editing projects/*.py."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
samples = [(root / "projects" / f"{n:02}.py").read_text(encoding="utf-8")
           for n in range(1, 11)]
samples += [(root / "basics" / f"{n:02}.py").read_text(encoding="utf-8")
            for n in range(1, 6)]
(root / "docs/examples.js").write_text(
    "const samples = " + json.dumps(samples, ensure_ascii=False, indent=2) + ";\n",
    encoding="utf-8",
)
