import os

LINE = (
    "Whisk 120g flour,2tsp baking powder,½tsp soda,2tbsp malt powder,"
    "180ml buttermilk,egg,30g butter,1tsp white miso till lumpy; "
    "rest 10min,fry 80ml medium-low in butter,flip at open bubbles,1min more."
)


# Malt powder brings the diner sweetness; white miso seasons it in place
# of separate sugar and salt, so the batter browns deep and savoury-sweet.
assert 1 <= len(LINE) <= 200
assert "\n" not in LINE and LINE.endswith(".")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
