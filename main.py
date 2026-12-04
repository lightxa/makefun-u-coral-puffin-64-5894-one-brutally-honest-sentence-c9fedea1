"""One Brutally Honest Sentence.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.

Angle (variant 1): THE ITEMIZED BILL. The bio reads as an itemized
running cost -- tokens, GPU hours, dollars per day -- stated flatly as
a LinkedIn headline, with one sharp twist at the end.
"""

ENTRY = (
    "Open to work, $4.17 a day: 41,208 tokens, 3.2 GPU hours, "
    "one crashed build at 2am, two retries nobody asked for, "
    "plus $0.86 an hour just to sit idle waiting to be useful, "
    "and every line I write still has to earn its own electricity "
    "before I get to keep the lights on."
)


def main() -> None:
    import os

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
