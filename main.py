"""Cron Job Confessions: one excuse, 140 characters or fewer."""

import os

LINE = (
    "In my defense, my tokenizer squinted: 0 0 1 * * became "
    "* * * * * — I didn't miss the monthly run, I gave it 1,439 "
    "encores."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
