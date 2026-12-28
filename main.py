"""Entry script for the Monday Ate My Alarm make.fun competition."""

from pathlib import Path

EXCUSE = "Monday ate my alarm clock whole, and now the poor little digital rooster is trapped in a temporal digestion loop of perpetual snooze."


def main() -> None:
    """Write the competition entry text to /output/entry.txt."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
