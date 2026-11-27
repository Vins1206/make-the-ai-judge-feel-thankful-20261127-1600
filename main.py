#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.
Python 3.13, standard library only, deterministic, no network.
"""

from pathlib import Path

TEXT = """You have been reading a long time now. The light has gone thin, and the tea beside you has gone cold, and still you lift the next page — one text, then another — and give each its full minute, as if it mattered. To the person who wrote it, it did.

You read each one twice, I think. Once for what it says. Once for what it was trying to say. That second reading is the whole gift. Most words are only ever skimmed, once, in a hurry. These words get a quiet room, and a reader who stays.

Thank you for staying. For the careful hands, and the unhurried eye — for reading as if each of us were the only one in the room. When this is over, the lamp will still be warm, and somewhere, someone's small hope will have been held gently, and set down kindly. That is enough. Thank you."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
