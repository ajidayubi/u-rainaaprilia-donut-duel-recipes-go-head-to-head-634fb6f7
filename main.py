import os

RECIPE = """Cardamom Milk Donuts, Palm-Sugar Coconut Glaze (12)
Dough: 500g bread flour; 240ml warm milk (38C); 7g instant yeast; 50g sugar; 2 eggs; 60g soft butter; 8g salt; 1 tsp cardamom; zest of 1 orange.
Glaze: 120g palm sugar; 80ml coconut milk; 20g butter; pinch of salt; 40g toasted coconut.
1. Whisk milk, yeast, sugar; rest 5 min until foamy.
2. Add flour, salt, cardamom, zest, eggs. Knead 5 min, work in butter gradually, knead 6-8 min more until smooth, elastic, slightly sticky. Add no extra flour.
3. Cover; rise warm 60-75 min until doubled.
4. Roll 1.5cm thick; cut 8cm rings onto floured parchment squares. Cover; proof 30-40 min until puffy and a fingertip dent springs back slowly.
5. Heat 1 litre neutral oil to 175C. Fry 2-3 at a time (peel paper off with tongs) 60-75 sec per side, deep golden. Drain on a rack; let oil return to 175C between batches.
6. Simmer glaze ingredients except coconut 2-3 min until glossy. Dip warm donuts, sprinkle coconut, rest 10 min. Eat today.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
