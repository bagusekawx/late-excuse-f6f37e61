import os

ENTRY = "Sorry I'm late — my cat sat on my keys, then negotiated their release for a second breakfast."


def main():
    assert 1 <= len(ENTRY) <= 160, "entry must fit the one-line limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
