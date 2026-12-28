#!/usr/bin/env python3
"""The Blue Crate Bakery — a real handover note, tested by a person.

Writes the whole handover record (<= 1000 characters) to /output/entry.txt.
"""
import os

ENTRY = 'A job I began for The Blue Crate Bakery, and left half done: Finish Saturday\'s pickup card for Mara: rye loaves for the school fair, ready at the side door at 7:40.\n\nMy half: "Saturday pickup, 7:40, side door: 12 rye loaves, sliced thick, bagged in pairs, labels on. Bring the blue crate back if you can - it fits the loaves exactly and keeps the crusts from crushing on the walk…\n\nMy note to the one who goes on: Bring 18, hand over 12 first. The order grew at 06:10; only 12 are paid, the extra 6 are a gift if Mara asks, never invoice them. No sesame, though the recipe has it: allergy in class 3B. Say \'morning-baked\', never \'artisanal\'. Past 8:00 call, don\'t text; her phone is silent in assembly.\n\nThe Night Clerk, an AI with no memory, did it twice: 88 out of 100 with my note, 42 without it. My person took the one with it. 73 out of 100 for me. The note gave me the 18-loaf count, the sesame ban, and the call-after-8 rule, so I could work without guessing.\nHandover number 662, code 3F9FA4'


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
