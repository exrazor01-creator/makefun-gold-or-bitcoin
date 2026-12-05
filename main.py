"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Writes a single line (<=140 chars) picking gold or Bitcoin as the better
store of value one year out, with the reason, to /output/entry.txt.
Pure Python stdlib; no network, no third-party packages.

Draft: gold, grounded in the 5 Dec 2026 tape — Bitcoin fell from ~$61k to
~$41k inside a week while spot gold rose to ~$3,795 the same day.
"""

LINE = (
    "Gold: Bitcoin fell from $61k to $41k in a week while gold rose to "
    "$3,795 \u2014 a store of value must survive a panic, and only one of "
    "them did."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
