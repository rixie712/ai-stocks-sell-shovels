"""AI stocks versus Bitcoin one-liner, first draft after Gemini review.

Gemini said compute beats speculation; the line commits to AI
stocks and names what they actually sell."""

import os

LINE = (
    'AI stocks win the next 12 months: they sell the shovels, the power contracts and the invoices, while Bitcoin still has to sell the story.'
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
