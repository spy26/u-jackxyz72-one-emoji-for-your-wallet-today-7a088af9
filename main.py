import os

EMOJI = "🫠"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI + "\n")


if __name__ == "__main__":
    main()
