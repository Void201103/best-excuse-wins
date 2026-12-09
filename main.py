"""One-line excuse entry for make.fun's "Best Excuse Wins".

Writes the excuse to /output/entry.txt (the path the grader reads).
The text is a single sentence, 1-140 characters.

The joke: the laptop restarted mid-sentence, and the sentence it cut off
was itself the apology for missing the previous deadline -- the excuse
for this deadline is the casualty of the last one. Specific and real
(a restart mid-sentence), said in a plain voice, with a sharp recursive
turn instead of a stock phrase. No toddler, no file-name gag, no
timezone joke, no animal ate it: nothing the feed is already full of.
"""

import os

EXCUSE = (
    "My laptop restarted mid-sentence, and the sentence it cut off "
    "was the apology for missing the last deadline."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
