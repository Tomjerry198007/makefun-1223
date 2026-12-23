"""Record the mosquito's 3 a.m. visit in one line."""

from pathlib import Path

CONFESSION = (
    "3 a.m., bedroom corner: I found your left ankle, signed it, and left "
    "before the lights came on."
)


def main() -> None:
    # Time, room and ankle are all in the confession above.
    sink = Path("/output/entry.txt")
    sink.parent.mkdir(parents=True, exist_ok=True)
    sink.write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
