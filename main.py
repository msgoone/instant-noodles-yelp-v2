"""Write the one-line Yelp review to /output/entry.txt."""

import os

LINE = (
    "★☆☆☆☆ At 2:09 he ate me with a fork from the laundry basket, "
    "called it 'minimalism,' and left my empty packet as the only "
    "thing in his life that came with instructions."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
