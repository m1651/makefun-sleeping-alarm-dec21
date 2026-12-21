import os

LINE = (
    "Sorry, I sat up, put both feet on the cold floor, then lay back "
    "down to celebrate my discipline and fell asleep mid-celebration."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
