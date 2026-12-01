"""One-kilo high-protein pizza pitch.

Writes a single short pitch (1-600 characters) for the 1 kg
high-protein pizza recipe to /output/entry.txt.
Deterministic, no network, no environment secrets, no eval.
"""

import os

PITCH = (
    "One kilo of pizza, 135 grams of protein, no compromise. The crust is two "
    "ingredients: 300 g fat-free Greek yoghurt folded into 250 g self-raising "
    "flour, rolled thin and baked until it blisters. Then 120 g tomato passata, "
    "150 g reduced-fat mozzarella melted into strings, 150 g chicken breast "
    "and 30 g turkey pepperoni. Twelve minutes in a home oven at 220°C "
    "and a kilo comes out golden and bubbling, cut into six slices, about "
    "22 g of protein in each. Real chicken, real cheese, real crust. This is "
    "not diet pizza — it is pizza, the highest-protein thing you will eat "
    "all week. Bake it tonight."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)
    print(f"Characters: {len(PITCH)}")


if __name__ == "__main__":
    main()
