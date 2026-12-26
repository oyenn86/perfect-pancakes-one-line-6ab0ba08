import os

ENTRY = "Whisk 2 cups flour, 2 tbsp malted milk powder, 2 tsp baking powder, 1/2 tsp soda, salt, 1 3/4 cups buttermilk, 1 egg; rest 10 minutes, fry in nutty brown butter at 375°F until bubbles pop, flip once."

assert "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
print(len(ENTRY))
