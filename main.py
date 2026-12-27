import os

# One-line entry: the perfect pancakes.
LINE = "Whisk 150g flour, 2 tsp baking powder, 1 tbsp sugar, 200ml milk, 1 egg and 20g melted butter; rest 5 min, fry ladles on medium 2 min until bubbles pop, flip 1 min."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
