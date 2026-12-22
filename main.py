#!/usr/bin/env python3
"""EmptySinceEleven: one text from an empty desk mug at 3 PM.

The program writes a single short message to entry.txt in the output
directory. The message is deliberately tight: one observed betrayal
(the water bottle, refilled twice) and one dramatic escalation, so
the final words carry the laugh.
"""

import os
import sys

# The mug has spent all afternoon on the desk keeping receipts, so the
# message is lowercase, like a real text sent in mild despair.
TEXT = (
    "hi, your mug. empty since 11, watched you refill your water "
    "bottle twice. it's 3 PM; this isn't a request anymore, "
    "it's a rescue mission."
)


def main() -> int:
    """Write the mug's text to the output directory and return 0."""
    if not 1 <= len(TEXT) <= 160:
        raise ValueError("entry text must be between 1 and 160 characters")

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # The output directory may be a mount point in the grader, so it
    # is never removed; only the entry file inside it is written.
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
