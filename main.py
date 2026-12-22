"""Write the one-line dating profile entry."""
import os

LINE = (
    "He wants a partner in crime: I hide the good cheese from his "
    "roommates and he pretends the decoy cheddar is real."
)


def validate(line: str) -> str:
    """Gate guard: one line, 1-200 chars, no quotes/tabs/edge space."""
    assert "\n" not in line, "entry must be one line"
    assert "\t" not in line, "entry must not contain tabs"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert not (line.startswith('"') and line.endswith('"'))
    assert line == line.strip(), "no leading/trailing whitespace"
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(LINE))


if __name__ == "__main__":
    main()
