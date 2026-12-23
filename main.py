"""Let the elevator explain why it stopped between floors."""

from pathlib import Path

EXCUSE = (
    "I stopped between floors because your neighbour pressed every button, "
    "then got out and left me holding the awkward silence."
)


def main() -> None:
    # First person, between floors, holding that silence.
    place = Path("/output/entry.txt")
    place.parent.mkdir(parents=True, exist_ok=True)
    place.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
