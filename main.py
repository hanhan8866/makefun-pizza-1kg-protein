# pizza-1kg-protein: save the pitch to /output/entry.txt
from pathlib import Path

PITCH = (
    "One kilo of pizza. 130 grams of protein. Zero sadness. "
    "Greek-yogurt dough \u2014 250 g flour, 200 g yogurt \u2014 bakes crisp "
    "in a normal oven at 220\u00b0C. Chicken breast and mozzarella do the "
    "heavy lifting, and twenty minutes later it smells like a pizzeria, "
    "not a gym. Eat half and you've had a full meal. The other half is "
    "why you made a whole kilo.\n"
)

def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PITCH, encoding="utf-8")

if __name__ == "__main__":
    main()
