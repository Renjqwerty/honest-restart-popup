"""The Honest One-Line Popup.

Writes one brutally honest 'Restart Required to Install Updates' popup line to
/output/entry.txt for make.fun's pairwise-judged comedy bounty.

The line was picked in a small writers' room: dozens of drafts, then a
head-to-head tournament judged with the contest's own published brief.
"""

import os
import sys

# Line B of the live A/B test: the top pooled rating of the writers' room,
# entered for blind round 2 so the contest's own judge can settle A versus B.
POPUP = (
    "Restart Required: You clicked 'Remind me later' 37 times. Consider yourself reminded. "
    "Restarting mid-interview, right after 'My greatest strength is time management.' "
    "[Restart now] [Restart now]"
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
