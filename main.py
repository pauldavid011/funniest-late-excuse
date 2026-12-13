import os

LINE = "Sorry I'm late — my GPS rerouted me through my childhood, and I had to stop and warn myself about the haircut."

assert 1 <= len(LINE) <= 200
assert "\n" not in LINE
assert LINE.strip() == LINE

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
