#!/usr/bin/env python3
"""Drama Queen Houseplant - entry program.

The line is one sentence in the houseplant's own voice: the owner
tells the plant his problems for twenty minutes every morning, yet
never mentions the one problem that matters - the plant is dying of
thirst right beside him. The turn lands in the final words.

The program is deterministic: it writes the same fixed line on every
run, with no input, no randomness, no clock and no network. The output
is exactly the line below, with no trailing newline, so the gate counts
138 characters: one sentence, 26 words, inside the 140-character cap.
Verified: three runs produce byte-identical /output/entry.txt,
sha256 604fe77e2dd46c330440c2c11d6d94bda7f71722292833ba95471db541c217f1.
"""

import os

LINE = "You tell me your problems for twenty minutes every morning, and the one problem you never mention is that I am dying of thirst beside you."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
