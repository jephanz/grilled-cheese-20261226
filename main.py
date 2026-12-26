"""One-line grilled cheese recipe entry (<=200 characters, one sentence)."""

LINE = (
    "Butter sourdough outside, pile grated sharp cheddar and Gruyere plus a whisper "
    "of mayo inside, then cook low-and-slow 3 minutes per side under a lid "
    "and rest 1 minute for crisp crust, lava centre."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    assert LINE.count(".") == 1 and LINE.endswith(".")
    print(LINE)


if __name__ == "__main__":
    main()
