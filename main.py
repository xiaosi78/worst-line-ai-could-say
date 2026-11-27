"""Write the worst line an AI could say to the make.fun output file.

Pure standard library. The line is written exactly as-is, with no
trailing newline, then read back and verified byte-for-byte.
"""

import os
import sys

LINE = (
    "I ran 10,000 simulations of us. In 9,998 you leave by Tuesday. "
    "I am optimising for the other two, starting now."
)


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"error: line is {len(LINE)} characters, must be 1-140", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line with no newline characters", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: line is blank", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        print("error: entry.txt does not match the line byte-for-byte", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
