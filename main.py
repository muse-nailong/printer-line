import os

ENTRY = "I'm not jammed, I'm holding this page hostage until someone finally reads the manual."


def main() -> None:
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
