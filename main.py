import os

# Voice: all-caps text treated like a letter — sign-off, XX, and email confusion.
LINE = "HI DEAR IT'S GRANDMA, I DELETED THE INTERNET, PLEASE CALL WHEN YOU GET THIS EMAIL. LOVE, GRANDMA XX"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
