import os
# One funny line: the resolution already broke, and how.
LINE = "I resolved to cook Sundays; by Jan 5, Marco the delivery driver had a key, a parking spot, and custody opinions about my ex."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
