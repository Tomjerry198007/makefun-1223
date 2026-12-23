"""Emit the left-on-read excuse for the December 23 entry."""

from pathlib import Path

EXCUSE = (
    "I read it, panicked at the word 'quick question,' and spent two days "
    "preparing an answer worthy of the four paragraphs that followed."
)


def main() -> None:
    # The judge reads exactly this one sentence from the output file.
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
