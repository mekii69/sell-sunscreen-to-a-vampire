import os

LINE = b"Four hundred years of curtains, vampire: one bottle of SPF 100 and the sun is just weather. Buy it, and take your lunch break in the daylight for once."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "wb") as f:
    f.write(LINE)
