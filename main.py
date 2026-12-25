import os

LINE = (
    "Ho ho ho — sorry, kid, I swapped chimneys with your neighbor: "
    "he's riding your new bike, and you've got his hemorrhoid cream."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
