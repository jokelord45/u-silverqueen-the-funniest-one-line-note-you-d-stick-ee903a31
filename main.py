"""Write one bathroom-mirror sticky note to /output/entry.txt."""

import os

NOTE = (
    "Morning, gorgeous — the toothpaste on your chin is just proof "
    "you showed up today. Now go be someone's favorite plot twist."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
