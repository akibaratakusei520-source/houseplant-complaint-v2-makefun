"""Houseplant one-line complaint."""
import os

LINE = "Day seven without water: I have updated my will, and you are getting the crispy leaves."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
