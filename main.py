"""The Honest One-Line Popup.

Writes one brutally honest 'Restart Required to Install Updates' popup line to
/output/entry.txt for make.fun's pairwise-judged comedy bounty.

The line was picked in a small writers' room: dozens of drafts, then a
head-to-head tournament judged with the contest's own published brief.
"""

import os
import sys

# The tournament winner: first in the polish round, 2-1 against the runner-up head to head.
POPUP = (
    "Restart Required: You have 47 tabs, an unsaved thesis and a deadline in 9 minutes. "
    "We have a 4 GB update that moves the volume icon 2 pixels. Guess who wins. "
    "[Restart now] [Cry, then restart]"
)

MAX_CHARS = 199  # the contest gate: 1 to 199 characters, not only white space


def main() -> int:
    text = POPUP.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"popup is {len(text)} characters; the gate takes 1 to {MAX_CHARS}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
