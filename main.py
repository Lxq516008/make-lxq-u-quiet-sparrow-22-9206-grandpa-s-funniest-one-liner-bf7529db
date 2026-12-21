import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Your grandma solved today's Wordle in two, then made tea like it was nothing. 51 years married — turns out I live with a shark.")
