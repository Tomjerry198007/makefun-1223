"""Save the phone's last words at three percent battery."""

from pathlib import Path

LINE = (
    "3% left, so I am dimming myself like a dying candle and saving my "
    "last breath for your two-factor code."
)


def main() -> None:
    # Battery low, priorities straight: the code gets the final glow.
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
