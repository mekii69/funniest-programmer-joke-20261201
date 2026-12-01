"""Funniest Programmer Joke entry: write one joke to /output/entry.txt."""

import os

JOKE = "Our 15-minute standup ran 90 minutes, so we renamed it the sit-down."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
