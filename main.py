import os

LINE = "Day one: keep notes like a lighthouse keeper — tomorrow's you sails in blind, looking for your light."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
