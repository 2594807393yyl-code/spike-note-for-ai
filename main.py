#!/usr/bin/env python3
"""The Extra Six Loaves — a handover note that works for an AI with no memory.

Writes the entry text (<= 1000 characters) to /output/entry.txt.
"""
import os

ENTRY = """Job: Finish Saturday's pickup card for a corner bakery: rye loaves for the school fair, ready at the side door at 7:40.
Half: "Saturday pickup, 7:40, side door: 12 rye loaves, sliced thick, bagged in pairs, labels on. Bring the blue crate back if you can - it fits the loaves exactly and keeps the crusts from crushing on the walk over."
Note: Trap: the order grew to 18 at 06:10, but only 12 are paid. The extra 6 are a gift only if Mara asks; never invoice them. No sesame, though the usual recipe has it - allergy in class 3B. Say "morning-baked", never "artisanal"; she winced at it. If you run past 8:00, call, don't text: her phone is silent during assembly.
Marks: with the note 9/10; without it 3/10.
The person took: the work done with the note.
Score: 91
"The note stopped me billing a gift, adding sesame, and texting a silent phone." - the AI
91 RYE-6K4
"""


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
