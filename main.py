"""Write a one-line excuse for forgetting to reply to a text.

The joke: a reply delayed in pursuit of perfection eventually makes
even a perfectly normal answer feel socially underprepared.
"""

from pathlib import Path

# One standalone sentence, comfortably under the 200-character limit.
# Naming the plain reply ("haha yeah") makes the delay concrete, and
# the plus-one turns "underdressed" into a second, visual punchline.
EXCUSE = (
    "Sorry, I waited so long for the perfect reply that a plain "
    "'haha yeah' now feels underdressed and needs a plus-one."
)

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the excuse to /output/entry.txt as UTF-8 with one newline."""
    sentence = EXCUSE.strip()
    if not sentence or len(sentence) > MAX_CHARS:
        raise ValueError(
            f"excuse must be 1-{MAX_CHARS} characters, got {len(sentence)}"
        )
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("excuse must be a single line")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(sentence + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
