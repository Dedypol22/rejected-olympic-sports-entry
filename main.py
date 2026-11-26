"""Rejected Olympic Sports entry for make.fun competition
u-motasimfuad-rejected-olympic-sports-9d83e7da.

Writes exactly one line — a rejected Olympic sport, funny enough for a
commentator to read with a straight face — to entry.txt, nothing else.
"""

import os

LINE = (
    "Synchronized Napping: athletes are judged on drool symmetry "
    "and how quietly the crowd tiptoes past."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match LINE exactly"
    assert 1 <= len(written.encode("utf-8")) <= 200, "entry.txt must be 1-200 characters"
    assert "\n" not in written, "entry.txt must be a single line, no newline"
    assert written.strip(), "entry.txt must not be only whitespace"
    print(LINE)


if __name__ == "__main__":
    main()
