"""AI stocks versus Bitcoin one-liner, Astra-reviewed.

Astra kept the clear thesis and replaced the familiar sell the
story ending with a fresher treasure map image."""

import os

LINE = (
    'AI stocks win the next 12 months: they sell the shovels, switches, servers, and power receipts; Bitcoin still has to convince everyone the treasure map is real.'
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
