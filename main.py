"""Your Pillow's Funniest One-Line Complaint About You.

Stdlib only, deterministic: writes entry.txt to MAKEFUN_OUTPUT_DIR
(default /output, created if needed) and prints the same line.
"""

import os
from pathlib import Path

# Two in the morning: a full rehearsal of tomorrow's big argument,
# delivered into the pillow. Nine in the meeting: "sounds good."
# The pillow kept the script; the tiredness gets blamed on it anyway.
ENTRY = (
    "You rehearse tomorrow's big argument into me at two in the morning, then walk "
    "into the meeting, say 'sounds good,' and blame me for being tired."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
