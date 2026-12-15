import os

TEXT = """Kitchen Perfumery: Inspired-by La Vie Est Belle (30.00g)
Original from public notes only, not the proprietary formula; use perfume fragrance oils.
Top: blackcurrant 0.40g; pear 0.60g.
Heart: iris 0.50g; jasmine 0.60g; orange blossom 0.50g.
Base: praline 0.80g; vanilla 0.60g; patchouli 0.20g; tonka bean 0.30g.
Perfumer's alcohol 25.50g. Total 30.00g (oils 4.50g, 15%).
1) Tare a clean glass bottle on a 0.01g scale; weigh base, heart, then top oils.
2) Add alcohol slowly, cap, and shake 30 seconds until clear.
3) Label/date; macerate 14 days cool and dark, shaking gently daily in week 1, then rest.
Sweet pear-praline over powdery iris, drying to vanilla-tonka.
Patch test first: dab a little inside your elbow, wait 24 hours, and do not use it if irritation occurs.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
