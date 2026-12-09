"""Write the cat's one-line review of its human's life choices.

The entry is a single line, at most 199 characters, written to
/output/entry.txt. The line reviews the human's working hours through
feline judgment: his 2am "hustle" is only worth anything to the cat
once he sits still long enough to be a lap.
"""

import os

LINE = 'He calls 2am "hustle"; I call it the hour he sits still enough to be a lap.'

MAX_CHARS = 199


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
