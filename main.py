"""Write the competition entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. Deterministic: the stored line in line.txt is copied verbatim
on every run, so repeated runs produce byte-identical output.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    line = (HERE / "line.txt").read_text(encoding="utf-8").strip()
    if not line or len(line) > 200:
        raise SystemExit("entry line must be 1-200 non-blank characters")
    if "\n" in line:
        raise SystemExit("entry line must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        output = Path(out_dir) / "entry.txt"
    else:
        output = HERE / "output" / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    data = line.encode("utf-8")
    output.write_bytes(data)
    # Self-check: what landed on disk must be exactly the stored line.
    if output.read_bytes() != data:
        raise SystemExit("output verification failed")


if __name__ == "__main__":
    main()
