#!/usr/bin/env python3
"""Write one dying phone battery's last words, one line, to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The line is inside the contest's 1-200
character gate. It is spoken by the battery itself in the first person:
concrete detail, no goodbye to the world, and the twist lands in the
last clause, where the battery files its own performance review with
the boss before the screen goes black.
"""

import os

# The battery stretched 1% across a whole morning routine, then
# filed its own performance review before the screen went black.
# The line uses 162 of the 200 characters, most of the cap, none wasted.
ENTRY = (
    "I stretched 1% across eleven minutes, three alarms, two snoozes, "
    "and your whole morning routine, and now I am dying mid-sentence, "
    "so tell your boss I did my best."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 200


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-200")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
