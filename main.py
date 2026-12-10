"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes exactly one original line (116 characters) to
/output/entry.txt. Deterministic, no network, no input.
"""

import os

ENTRY = (
    "My toddler hid my keys in her toy oven, charged two biscuits "
    "to reveal them, then phoned my boss to ask for a raise."
)


def main() -> None:
    # Gate: 1-120 characters, one line, not only whitespace.
    assert 1 <= len(ENTRY.strip()) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
