"""Tests the same soybean yield model four ways and saves the summary to results.json.

Run: python evaluate.py US_soyb.csv [output folder]
The county file isn't included in this repository (see README). It needs the columns GEOID, STATEFP, year, sm, precip,
tmean, vpdmean, ln_farmfertN-kg-perha, ln_farmfertP-kg-perha and ln_yield.
"""
import json
import sys
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GroupKFold, train_test_split

FEATURES = ["sm", "precip", "tmean", "vpdmean", "ln_farmfertN-kg-perha", "ln_farmfertP-kg-perha"]
d = pd.read_csv(sys.argv[1], dtype={"GEOID": str, "STATEFP": str}).reset_index(drop=True)
X = pd.get_dummies(d[FEATURES + ["STATEFP"]], columns=["STATEFP"], dtype=float)
y = d.ln_yield
YEARS = sorted(int(v) for v in d.year.unique())


def fit(train, seed=0):
    return RandomForestRegressor(300, max_features="log2", min_samples_split=5, random_state=seed, n_jobs=2).fit(X.loc[train], y.loc[train])


def score(actual, guess):
    """R2 plus the typical size of a miss, as a percentage of the real yield."""
    e = guess - actual
    miss = np.abs(np.exp(e) - 1) * 100
    return {"r2": round(float(1 - (e ** 2).sum() / ((actual - actual.mean()) ** 2).sum()), 3), "miss": round(float(miss.mean()), 1),
            "bias": round(float((np.exp(e.mean()) - 1) * 100), 1), "n": int(len(e))}


def county_average(train, test):
    """The simple rule: a county's average in the training years, or its state's average if the county is new."""
    t = d.loc[train]
    return d.loc[test].GEOID.map(t.groupby("GEOID").ln_yield.mean()).fillna(d.loc[test].STATEFP.map(t.groupby("STATEFP").ln_yield.mean())).fillna(t.ln_yield.mean())


out = {"rows": len(d), "counties": int(d.GEOID.nunique()), "years": YEARS}
runs = []
for seed in range(10):
    a, b = train_test_split(d.index, test_size=.3, random_state=seed)
    runs.append((score(y[b], pd.Series(fit(a, seed).predict(X.loc[b]), b)), score(y[b], county_average(a, b))))
for i, who in enumerate(["model", "simple"]):
    out.setdefault("mixed", {})[who] = {k: round(float(np.mean([r[i][k] for r in runs])), 3) for k in ["r2", "miss"]}
out["mixed"]["r2_range"] = [min(r[0]["r2"] for r in runs), max(r[0]["r2"] for r in runs)]

p, q = pd.Series(0.0, d.index), pd.Series(0.0, d.index)
for tr, te in GroupKFold(5).split(X, y, d.GEOID):
    p.iloc[te], q.iloc[te] = fit(d.index[tr]).predict(X.iloc[te]), county_average(d.index[tr], d.index[te])
out["new_county"] = {"model": score(y, p), "simple": score(y, q)}

out["new_year"], guess, simple = {}, pd.Series(0.0, d.index), pd.Series(0.0, d.index)
for yr in YEARS:
    a, b = d.index[d.year != yr], d.index[d.year == yr]
    guess[b], simple[b] = fit(a).predict(X.loc[b]), county_average(a, b)
    out["new_year"][yr] = {"model": score(y[b], guess[b]), "simple": score(y[b], simple[b]), "yield": round(float(d.loc[b, "yield"].mean()), 3)}
out["new_year"]["all"] = {"model": score(y, guess), "simple": score(y, simple)}

# How much would 1 degree C of warming change yields? Ask six models, each missing one year. Only average temperature changes.
warm = X.copy()
warm["tmean"] += 1
out["warming"] = {}
for yr in YEARS:
    m = fit(d.index[d.year != yr])
    out["warming"][yr] = round(float((np.exp((m.predict(warm) - m.predict(X)).mean()) - 1) * 100), 2)

out["next_year"], G, S = {}, [], []
for yr in YEARS[2:]:
    a, b = d.index[d.year < yr], d.index[d.year == yr]
    g, s = pd.Series(fit(a).predict(X.loc[b]), b), county_average(a, b)
    G.append(g); S.append(s)
    out["next_year"][yr] = {"model": score(y[b], g), "simple": score(y[b], s)}
G, S = pd.concat(G), pd.concat(S)
out["next_year"]["all"] = {"model": score(y[G.index], G), "simple": score(y[S.index], S)}

folder = sys.argv[2] if len(sys.argv) > 2 else "."
json.dump(out, open(folder + "/results.json", "w"), indent=1)
with open(folder + "/results.js", "w") as f:
    f.write("// Written by evaluate.py\nconst RESULTS = " + json.dumps(out) + ";\nif (typeof module !== 'undefined') module.exports = RESULTS;\n")
print(json.dumps(out, indent=1))
