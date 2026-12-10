"""Write a yudane donut recipe with lemon and thyme glaze to /output/entry.txt."""

import os

RECIPE = """Yudane Donuts with Lemon and Thyme Glaze (12)
Yudane: stir 50g bread flour with 50ml boiling water into a paste; cover and rest 1 hour.
Dough: 450g bread flour, 45g sugar, 7g instant yeast, 8g salt, zest of 1 lemon, 190ml milk at 30C, 1 egg (50g), yudane in pieces, 55g soft butter. Knead 9-11 min to a smooth ball. Rise covered 60 min until doubled. Cut into 12 pieces of 71g, roll balls, rest 10 min, flatten to 9cm discs and cut 3cm holes. Proof 30 min until puffy.
Heat 1.5L oil to 175C. Fry 3 at a time, 60-80 sec per side. Drain on a rack 3 min. Let oil return to 175C between batches.
Glaze: whisk 180g icing sugar, 35ml lemon juice, 10ml milk, 1 tsp finely chopped thyme leaves, pinch salt. Dip tops while warm; rest 10 min to set. Bright lemon first, thyme quietly behind it. The yudane keeps the crumb moist for a day longer than a plain dough. If the dough feels sticky, knead 2 more minutes before adding flour; extra flour makes rings tough. Serve within 4 hours."""


def write_recipe(path: str) -> None:
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        write_recipe("/output/entry.txt")
    except OSError:
        # Local runs without a writable /output still produce the entry.
        write_recipe("entry.txt")


if __name__ == "__main__":
    main()
