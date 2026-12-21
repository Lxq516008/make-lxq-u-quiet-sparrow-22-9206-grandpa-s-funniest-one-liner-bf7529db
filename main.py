import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Your grandma got today's Wordle in two, then made tea like nothing happened. 51 years married and I just realized I live with a shark.")
