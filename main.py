import os

CARD = """Crispy Tuna Rice Cakes, Soy-Vinegar Dip
Serves 1 (6 cakes), 15 min, one pan.

Need: 250 g cold cooked rice; 145 g tin tuna,
drained hard (~100 g); 1 egg; 2 tbsp cornflour;
2 spring onions (or 1 tsp onion powder); 1 tsp
soy; 1/2 tsp chilli flakes; 1/4 tsp pepper; 2 tbsp
oil. Dip 2:1:1: soy, vinegar, water (2/1/1 tbsp)
+ 1 tsp sugar, stirred till dissolved.

1. Fork tuna fine; add rice, egg, cornflour, onion,
soy, chilli, pepper. Mix till grains are coated:
sticky, not wet. Rest 2 min.
2. Wet hands: press 6 cakes, 1.5 cm thick, firm edges.
3. Non-stick pan, medium heat, oil shimmering.
Cakes in, hands off 3 min; flip once, 2-3 min
more, deep golden both sides.
4. Drain 30 sec. Eat hot, dipped not drowned.

Pro tip: day-old rice is the secret - dry grains
crisp, wet grains steam and split. Fresh rice?
Chill spread out 10 min, add 1 tsp cornflour.
No tuna: 100 g salmon, mashed chickpeas or
leftover chicken work the same.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CARD)

if __name__ == "__main__":
    main()
