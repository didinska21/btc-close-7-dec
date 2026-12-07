"""Write the fixed Bitcoin closing-price entry using Python 3.13's stdlib."""

from pathlib import Path


ENTRY = (
    "Bitcoin closes 7 December 2026 at $48,150. "
    "After the 5 December capitulation low of $40,833, BTC closed 6 December "
    "at $46,429 (+7.8%) and printed $47,788 on 7 December, so short-covering "
    "momentum carries the close just past $48,000."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
