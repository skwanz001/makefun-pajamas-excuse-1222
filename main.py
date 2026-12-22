"""Write the one-line pajamas excuse to /output/entry.txt (stdlib only)."""

import os

LINE = (
    "These pajamas survived three breakdowns, one gas-station sushi, "
    "and my ex's 'u up?' text — changing now would be abandoning a witness."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
