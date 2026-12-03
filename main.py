"""Late Line, Big Laugh — make.fun entry.

Writes one funny excuse for being late to work to /output/entry.txt.

Run:
    python3 main.py

The grader runs this program in a sandbox (Python 3.13, no network,
60 seconds per run, two runs) and reads /output/entry.txt. The file
holds exactly one line — 59 characters, no trailing newline — which the
sealed gate scorer checks is UTF-8 text of 1 to 140 characters.
"""

from pathlib import Path

# Entry line, chosen by Hendra on 3 Dec 2026 — one line, 59 characters.
ENTRY = "My alarm clock joined a union and refused to work before 9."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
