# Halloween resignation, filed permanently.
import os

LINE = (
    "31 October 2031: Death clocks in for his busiest night, sees eight "
    "billion costumes of himself, takes it personally, and quits — permanently."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(LINE)
