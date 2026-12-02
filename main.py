#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry.

Writes the one line a GPS says out loud at the moment it finally gives up
on you to /output/entry.txt (and prints it). The line is the device itself
speaking, in its flat, faintly passive-aggressive voice: it has watched the
driver ignore it eleven times, miss the same exit twice, and end up in a
lake — so it quits on the spot, and hands the job to the lake.
"""

import os

MESSAGE = (
    "You ignored me eleven times, missed the same exit twice, "
    "and now we're in a lake. I quit. Ask the lake."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(MESSAGE) <= 200, f"message is {len(MESSAGE)} chars, must be 1-200"
    assert MESSAGE.strip(), "message must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(MESSAGE)
    print(MESSAGE)


if __name__ == "__main__":
    main()
