"""The Houseplant's Long Memory — one line, the note the plant leaves.

Tournament winner (specificity 5 / surprise 5 / freshness 5): the receipt
is the mechanism — polite surface ("Don't worry"), concrete plant detail
(third leaf dropped), and the exact number of days as the sting.
Runner-up was the Day-11 will ("leaves writing their own will"); the
receipt won because it names the forgetter with evidence, not a metaphor.
"""
import os

LINE = (
    "I dropped my third leaf today. Don't worry, I kept the receipt \u2014 "
    "it says you last watered me 9 days ago."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
