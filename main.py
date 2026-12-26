import os

ENTRY = "I'll leave in five minutes, just as soon as I find the keys I put somewhere safe last night so this wouldn't happen."


LIMIT = 240


def validate(text):
    assert text == text.strip() + "\n"
    assert "\n" not in text.strip()
    assert text.strip().endswith(".")
    assert 1 <= len(text.strip()) <= LIMIT, len(text.strip())
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(validate(ENTRY + "\n"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
