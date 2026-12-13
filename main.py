"""One-line Yelp review written by a video game character."""

import os

LINE = (
    "★★☆☆☆ Player rams me into walls to 'test the physics,' skips every cutscene I rehearsed, "
    "hoards 99 elixirs 'for later,' dies to the tutorial slime, then blames my hitbox."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
