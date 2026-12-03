from pathlib import Path

LINE = "Four hundred years of curtains, vampire: one bottle of SPF 100 and the sun is just weather. Buy it, and take your lunch break in the daylight for once."

ENTRY_PATH = Path("/output/entry.txt")
ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
payload = LINE.encode("utf-8")
ENTRY_PATH.write_bytes(payload)
