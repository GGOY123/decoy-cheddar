"""Write the one-line dating profile entry."""
import os

LINE = (
    "He wants a partner in crime: I hide the good cheese from his "
    "roommates and he pretends the decoy cheddar is real."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
