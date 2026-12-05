"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Writes a single line (<=140 chars) picking gold or Bitcoin as the better
store of value one year out, with the reason, to /output/entry.txt.
Pure Python stdlib; no network, no third-party packages.

Draft: gold, grounded in the 5 Dec 2026 tape — Bitcoin fell from ~$61k to
~$41k inside a week while spot gold rose to ~$3,795 the same day.

Revision: face gold's own risk head-on (criterion 5) — gold pays no yield,
and say so in the line instead of hiding it; the concession makes the
panic-test argument land harder. Drop the padded tail ("and only one of
them did") and tighten 139 -> 127 chars.
"""

LINE = (
    "Gold: it pays nothing, yet as Bitcoin fell $61k to $41k in a week, "
    "gold rose to $3,795 \u2014 a store of value must hold in a panic."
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
