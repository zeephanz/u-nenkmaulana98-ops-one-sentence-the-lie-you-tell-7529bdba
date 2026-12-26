"""One sentence: the morning lie, written to /output/entry.txt."""
import os

LINE = "Today I'll answer messages before they turn into apologies, I tell my phone at 7:04, then check the weather in a city I don't live in to avoid the first one."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
