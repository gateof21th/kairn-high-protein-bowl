"""Write the one-line high-protein snack bowl entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Mash 1 can tuna with Greek yogurt, hot sauce, lemon, pickle, red onion "
    "& black pepper; top cheddar, cucumber, crushed crackers—creamy, spicy, tangy, "
    "crunchy in 4 min, ~35g protein."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
