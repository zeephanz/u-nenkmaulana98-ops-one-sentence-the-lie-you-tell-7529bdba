import os

LINE = (
    "I'll definitely send that message today; I just need to rehearse it in "
    "the shower one more time, like I have every morning since Tuesday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
