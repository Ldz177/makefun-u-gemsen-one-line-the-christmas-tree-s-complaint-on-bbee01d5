"""Write the Christmas tree's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "You hung your wishes on me for 24 nights; at 6:03, mine is simple: "
    "please stop stepping on my skirt."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
