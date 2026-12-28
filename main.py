import os

TEXT = (
    "You labeled 6 a.m. Sunday 'gym' forty-one weeks in a row, "
    "so this morning I stopped cosigning the lie."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
