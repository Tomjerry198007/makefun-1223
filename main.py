"""Write the fridge's dating profile as a single line."""

from pathlib import Path

PROFILE = (
    "Emotionally available man seeks someone who can finish leftovers before "
    "they become science; three mustards, one brave yogurt, no games."
)


def main() -> None:
    # One profile line, straight from the cold shelf to the judge.
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PROFILE, encoding="utf-8")


if __name__ == "__main__":
    main()
