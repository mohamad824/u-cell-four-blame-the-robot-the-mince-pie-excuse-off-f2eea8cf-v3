import os

LINE = "Quality control: I consumed the last mince pie at 06:41 to prevent Santa's calorie audit; crumbs logged as 0.00% guilt, and I regret nothing but the raisin."

assert 135 <= len(LINE) <= 158, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)

print(len(LINE))
