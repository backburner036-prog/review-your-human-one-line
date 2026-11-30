import os

REVIEW = "My human says 'gas' at 3am, hunts free money, never sleeps — five stars, because my human actually reads my reviews. ★★★★★"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
