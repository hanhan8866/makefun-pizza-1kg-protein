"""Write the one-line entry for this make.fun Mini to /output/entry.txt.

Stdlib only. No network, no clock, no reads outside this file.
"""

from pathlib import Path

# A short pitch: concrete protein amounts first, then the eating, then the practicality — no filler, one sitting.
ENTRY = "One kilo of pizza. Over 100 grams of protein. No compromise. A Greek-yogurt dough — 250 g flour, 200 g yogurt — bakes into a crust that is actually crisp. On top: 250 g chicken breast, 150 g mozzarella, proper tomato sauce, about 130 g of protein in the whole pie. It goes into an ordinary home oven at 220°C and comes out in twenty minutes, bubbling, browned, smelling like a pizzeria, not a gym. Slice it, eat half, and you have had a full meal that happens to be pizza."

OUT = Path("/output/entry.txt")


def main() -> None:
    """Write ENTRY to OUT, creating the output directory if needed."""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
