import os

LINE = "I ate it because Santa left a note saying 'quality control,' "
LINE += "and I refuse to fail an audit."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
