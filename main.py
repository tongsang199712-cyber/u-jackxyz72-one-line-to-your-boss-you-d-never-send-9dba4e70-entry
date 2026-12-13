"""Entry for make.fun bounty: One Line to Your Boss You'd Never Send.

Writes one line to a boss that would never be sent - one exact moment,
no consequences - to /output/entry.txt.
Gate: UTF-8 text, 1 to 200 characters, single line.
"""

import os

LINE = (
    "I quit bringing ideas to the all-hands after mine came back on your "
    "slides - your name on it, my typo fixed, my weekend spent building it."
)


def main():
    assert "\n" not in LINE, "gate: single line"
    assert 1 <= len(LINE) <= 200, f"gate: 1-200 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"[{len(LINE)} chars]")


if __name__ == "__main__":
    main()
