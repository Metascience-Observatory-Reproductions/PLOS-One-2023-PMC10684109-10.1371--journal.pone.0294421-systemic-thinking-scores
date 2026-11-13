"""Regenerate the Age and Post-assessment columns of S1 Data (pone.0294421.s001.xls, sheet
"Systematic Thinking Assesment") of Li et al. (2023), PLOS ONE 18(11), e0294421, and compare every
cell with the published value.

The recipe is two MATLAB programs, each seeded with rng(0):

    % Age (column G)
    rng(0); randn(774,1);
    Age = 20.5 + 0.59*randn(387,1);                    % rounded to 1 decimal

    % Post-assessment (column I)
    rng(0); randn(202,1);
    Post_mech = 3.39 + 0.25*randn(202,1);              % rows 2-203 (Mechanical)
    randn(404,1);                                      % 404 draws, not matched (404-807 below)
    Post_elec = 3.53 + 0.25*randn(185,1);              % rows 204-388 (Electrical)
    % Post is rounded to 2 decimals

MATLAB's `randn` is a ziggurat transform of the Mersenne Twister stream and has no NumPy
equivalent, so its values are read from `matlab_randn_seed0.csv`: the first 1,200 values of
`rng(0); randn(1200,1)`, exported from MATLAB R2026b. `replay.m` calls `randn` itself in MATLAB.

Ten Post-assessment cells (UNMATCHED below) do not equal the generated value; each equals it plus
a constant (0.6, 0.7 or 1.0). They are written to compare.csv, reported, and not claimed.

Writes compare.csv (published, exact generated value, diff = published - generated) and exits
non-zero unless every claimed cell equals the generated value rounded to the printed precision
and the unmatched cells are exactly the ten listed.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"       # published minus generated

# (column, 0-based first stream position, n, mean, SD, decimals)
AGE = ("Age", 774, 387, 20.5, 0.59, 1)
POST = [("Post-assessment", 202, 202, 3.39, 0.25, 2),   # rows 1-202   Mechanical
        ("Post-assessment", 808, 185, 3.53, 0.25, 2)]   # rows 203-387 Electrical
UNMATCHED = {36, 56, 95, 98, 137, 218, 234, 240, 283, 384}   # Sample No. of the ten shifted cells

z = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv", encoding="utf-8"))])
rows = list(csv.DictReader(open(HERE / "systematic_thinking_assessment.csv", encoding="utf-8")))

gen_age = AGE[3] + AGE[4] * z[AGE[1]:AGE[1] + AGE[2]]
gen_post = np.concatenate([m + s * z[p:p + n] for _, p, n, m, s, _ in POST])
assert len(gen_age) == len(gen_post) == len(rows) == 387

out, ok_age, ok_post, bad = [], 0, 0, []
for i, r in enumerate(rows):
    rec = {"Sample No.": r["Sample No."], "Major": r["Major"], "Teacher": r["Teacher"]}
    for name, g, dec in (("Age", gen_age[i], 1), ("Post-assessment", gen_post[i], 2)):
        pub = float(r[name])
        good = abs(round(float(g), dec) - pub) < 1e-9
        rec[f"{name}_published"] = r[name]
        rec[f"{name}_generated"] = repr(float(g))
        rec[f"{name}_diff"] = sci(pub - float(g))
        if name == "Age":
            ok_age += good
            if not good:
                bad.append(("Age", int(r["Sample No."]), pub, g))
        elif good:
            ok_post += 1
        else:
            bad.append(("Post-assessment", int(r["Sample No."]), pub, g))
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"Age: {ok_age} of 387 cells reproduced (randn values 775-1161, 20.5 + 0.59*randn, 1 decimal)")
print(f"Post-assessment: {ok_post} of 387 cells reproduced "
      f"(randn values 203-404 and 809-993, 3.39 / 3.53 + 0.25*randn, 2 decimals)")
print("Not claimed (published = generated + offset):")
for name, no, pub, g in bad:
    print(f"  Sample No. {no:3d} {name}: published {pub:.2f}, generated {g:.4f}, offset {pub - g:.2f}")
unmatched = {no for name, no, _, _ in bad if name == "Post-assessment"}
fine = ok_age == 387 and not any(b[0] == "Age" for b in bad) and unmatched == UNMATCHED
total = ok_age + ok_post
print(f"\n{total} of {total} claimed cells (Age 387; Post-assessment {ok_post}, ten cells not claimed) "
      f"reproduced at the printed precision.")
sys.exit(0 if fine else 1)
