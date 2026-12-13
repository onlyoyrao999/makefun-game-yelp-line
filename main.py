import os

LINE = "★☆☆☆☆ Would not respawn: parked me AFK in lava during lunch, fed me to the same boss 31 times, hoarded 400 potions 'for later,' then rage-quit and blamed my hitbox."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
