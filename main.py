from pathlib import Path

LINE = "Four hundred years of curtains, vampire: one bottle of SPF 100 and the sun is just weather. Buy it, and take your lunch break in the daylight for once."

output_path = Path("/output/entry.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(LINE, encoding="utf-8")
