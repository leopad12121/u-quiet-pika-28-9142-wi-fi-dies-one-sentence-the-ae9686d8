"""Write the one-line entry to entry.txt.

The line is fixed, so every run writes identical bytes.
Brief: Wi-Fi dies: one funny sentence describing the backup plan, max 240 characters.
"""

import os

ENTRY_TEXT = 'When the Wi-Fi dies, I discover I own 4,000 unread books, a board game missing half its pieces, and a family I apparently live with.'
CAP = 240


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    with open(path, encoding="utf-8") as handle:
        saved = handle.read()
    assert saved == ENTRY_TEXT
    assert "\n" not in saved
    assert len(saved) <= CAP, len(saved)
    print(f"entry delivered: {len(saved)} characters (cap {CAP})")


if __name__ == "__main__":
    main()
