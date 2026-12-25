"""Write the one-line high-protein snack bowl entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Mash drained tuna with Greek yogurt, mustard, hot sauce, lemon, pickle "
    "& red onion; top cheddar, cucumber, crushed crackers—creamy, spicy, "
    "crunchy, no-cook, 4 min, ~35g protein."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
