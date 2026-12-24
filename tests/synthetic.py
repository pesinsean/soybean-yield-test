"""Runs evaluate.py on made-up data where yields swing by year for reasons the model can't see.

The new-year test should then look worse than the random test. Run: python tests/synthetic.py
"""
import json
import pathlib
import subprocess
import sys
import tempfile
import numpy as np
import pandas as pd

rng, rows = np.random.default_rng(1), []
swing = {2012: -.5, 2013: .1, 2014: -.1, 2015: .3, 2016: .5, 2017: 0}
for c in range(120):
    state, base = str(c % 6 + 10), rng.normal(0, .1)
    for year, s in swing.items():
        rain = rng.normal(100 + 10 * s, 5)  # a clue that gives away the year, but not what happens in a new one
        ln = 3.8 + base + s + rng.normal(0, .05)
        rows.append([state + f"{c:03d}", state, year, rng.uniform(.1, .4), rain, rng.normal(22, 1) + year - 2012, rng.uniform(1.5, 5), 4.7, 2.9, np.exp(ln), ln])
cols = ["GEOID", "STATEFP", "year", "sm", "precip", "tmean", "vpdmean", "ln_farmfertN-kg-perha", "ln_farmfertP-kg-perha", "yield", "ln_yield"]
here = pathlib.Path(__file__).resolve().parent.parent
with tempfile.TemporaryDirectory() as t:
    pd.DataFrame(rows, columns=cols).to_csv(t + "/fake.csv", index=False)
    subprocess.run([sys.executable, str(here / "evaluate.py"), t + "/fake.csv", t], check=True, stdout=subprocess.DEVNULL)
    r = json.load(open(t + "/results.json"))
a, b = r["mixed"]["model"]["miss"], r["new_year"]["all"]["model"]["miss"]
assert b > 1.5 * a, (a, b)
print(f"ok: random test misses by {a:.0f}%, new-year test by {b:.0f}%")
