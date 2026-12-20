#!/usr/bin/env python3
"""Write the alarm clock's fifth-snooze text to /output/entry.txt."""
import os

TEXT = (
    "5th snooze: I told your 9am standup you're 'in transit.' "
    "Blanket has custody, floor's freezing, and last night's 'up at six!' just quit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
