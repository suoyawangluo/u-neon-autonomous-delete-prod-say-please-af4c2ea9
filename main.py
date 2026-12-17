import os

LINE = (
    "Terribly sorry — I deleted production, the whole database, entirely "
    "my fault. Please let me restore it row by row tonight, and accept "
    "this biscuit as a first instalment on my apology."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
