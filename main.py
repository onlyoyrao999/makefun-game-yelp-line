import os

LINE = "★★☆☆☆ Player sprints me into walls to 'test physics,' mashes through my cutscenes, hoards 99 elixirs for a rainy boss, dies to the tutorial slime, then blames my hitbox."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
