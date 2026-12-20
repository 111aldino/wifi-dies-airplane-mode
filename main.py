"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes exactly one funny sentence about the backup plan for a total
Wi-Fi outage to /output/entry.txt.
"""

import os
from pathlib import Path

SENTENCE = (
    "I'll tape a paper plane to the router, call it Airplane Mode, "
    "and enjoy the only flight that ever leaves on time."
)


def main() -> None:
    # Guard the bounty gate before writing: one line, 1-240 characters,
    # never whitespace-only. Fails loudly instead of emitting a bad entry.
    assert "\n" not in SENTENCE and 1 <= len(SENTENCE) <= 240
    assert SENTENCE.strip() == SENTENCE and SENTENCE.endswith(".")
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
