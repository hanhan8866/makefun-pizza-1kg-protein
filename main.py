# pizza-1kg-protein: write the short pitch to /output/entry.txt
import os

ENTRY = "One kilo of pizza. Over 100 grams of protein. No compromise. A Greek-yogurt dough — 250 g flour, 200 g yogurt — bakes into a crust that is actually crisp. On top: 250 g chicken breast, 150 g mozzarella, proper tomato sauce, about 130 g of protein in the whole pie. It goes into an ordinary home oven at 220°C and comes out in twenty minutes, bubbling, browned, smelling like a pizzeria, not a gym. Slice it, eat half, and you have had a full meal that happens to be pizza."

def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(ENTRY)

write_entry()
