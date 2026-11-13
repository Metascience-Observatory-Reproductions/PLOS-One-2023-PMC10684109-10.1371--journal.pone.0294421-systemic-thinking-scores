"""Consistency checks on S1 Data (pone.0294421.s001.xls, sheet "Systematic Thinking Assesment")
of Li et al. (2023), PLOS ONE 18(11), e0294421. Checks 5 and 6 read the MATLAB randn values in
matlab_randn_seed0.csv; the others need no generator.
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "systematic_thinking_assessment.csv", encoding="utf-8")))
z = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv", encoding="utf-8"))])
num = lambda c: np.array([float(r[c]) for r in rows])
age, pre, post, exp = num("Age"), num("Pre-assessment"), num("Post-assessment"), num("Experience")
major = np.array([r["Major"] for r in rows])
gender = np.array([r["Gender"].strip() for r in rows])
teacher = [r["Teacher"] for r in rows]
mech, elec = slice(0, 202), slice(202, 387)
UNMATCHED = [35, 55, 94, 97, 136, 217, 233, 239, 282, 383]     # 0-based rows (Sample No. 36, 56, ...)
imp = post - pre

print("1. Sizes (paper, 3.2: 387 participants; 202 mechanical, 185 electrical; 322 male, 65 female)")
print(f"   rows {len(rows)}; Mechanical {int((major == 'Mechanical').sum())}, Electrical {int((major == 'Electrical').sum())}; "
      f"Male {int((gender == 'Male').sum())}, Female {int((gender == 'Female').sum())}")
print(f"   Mechanical rows are the first 202 (teachers 1#-8#): {bool(np.all(major[mech] == 'Mechanical'))}; "
      f"Electrical rows the last 185 (teachers 9#-16#): {bool(np.all(major[elec] == 'Electrical'))}")
print(f"   'Female' is written with a trailing space in {sum(r['Gender'] == 'Female ' for r in rows)} of "
      f"{sum(r['Gender'].strip() == 'Female' for r in rows)} cells")
print(f"   decimals: Age 1 decimal {bool(np.all(np.abs(age * 10 - np.round(age * 10)) < 1e-6))}, "
      f"Pre/Post 2 decimals {bool(np.all(np.abs(pre * 100 - np.round(pre * 100)) < 1e-6) and np.all(np.abs(post * 100 - np.round(post * 100)) < 1e-6))}")

print("\n2. Age (paper: 'mean age ... 20.5 years, with a standard deviation of 0.59 years')")
print(f"   sample mean {age.mean():.3f}, sample SD {age.std(ddof=1):.3f}; recipe parameters 20.5 and 0.59")

print("\n3. Table 3 recomputed from the sheet (paper's value in brackets)")
paper = {"Overall": (2.83, 3.46, 22.3, 2.38), "Mechanical": (2.77, 3.39, 22.4, 2.30), "Electrical": (2.89, 3.53, 22.1, 2.47)}
for nm, sl in (("Overall", slice(0, 387)), ("Mechanical", mech), ("Electrical", elec)):
    a, b = pre[sl], post[sl]
    d_pooled = (b.mean() - a.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)
    p = paper[nm]
    print(f"   {nm:10s} pre {a.mean():.2f} [{p[0]}]  post {b.mean():.2f} [{p[1]}]  increase {100 * (b.mean() / a.mean() - 1):.1f}% [{p[2]}%]"
          f"  Cohen's d (pooled SD) {d_pooled:.2f} [{p[3]}]  paired-t p {'< 1e-100' if stats.ttest_rel(b, a).pvalue < 1e-100 else stats.ttest_rel(b, a).pvalue}")
print("   Cohen's d on the paired differences (mean/SD of post - pre): "
      f"{imp.mean() / imp.std(ddof=1):.2f}")

print("\n4. Gender and teacher experience (paper, 4.1: gender P = 0.12; experience vs improvement r = 0.071;"
      " 3.2: 'average of 6.5 years')")
male = gender == "Male"
print(f"   improvement (post - pre), male vs female: pooled t-test p = {stats.ttest_ind(imp[male], imp[~male]).pvalue:.2f}; "
      f"Welch p = {stats.ttest_ind(imp[male], imp[~male], equal_var=False).pvalue:.2f}; "
      f"relative improvement p = {stats.ttest_ind((imp / pre)[male], (imp / pre)[~male]).pvalue:.2f}")
tchr = list(dict.fromkeys(teacher))
exp_t = np.array([exp[teacher.index(t)] for t in tchr])
imp_t = np.array([imp[[i for i, t in enumerate(teacher) if t == k]].mean() for k in tchr])
print(f"   {len(tchr)} teachers; Experience is constant within a teacher; mean over teachers {exp_t.mean():.2f}")
print(f"   Pearson r, Experience vs improvement: per student {np.corrcoef(exp, imp)[0, 1]:.3f}; "
      f"per teacher (mean improvement) {np.corrcoef(exp_t, imp_t)[0, 1]:.3f}")

print("\n5. Post-assessment parameters (reads matlab_randn_seed0.csv)")
def region(y, x, half):
    A = np.vstack([np.ones(len(x)), x]).T
    Aub, bub = np.vstack([A, -A]), np.concatenate([y + half, -y + half])
    out = []
    for k in range(2):
        c = np.zeros(2); c[k] = 1
        lo = linprog(c, A_ub=Aub, b_ub=bub, bounds=[(None, None)] * 2)
        hi = linprog(-c, A_ub=Aub, b_ub=bub, bounds=[(None, None)] * 2)
        out.append((lo.x[k], hi.x[k]))
    return out
zp = np.concatenate([z[202:404], z[808:993]])
ok = np.array([i not in UNMATCHED for i in range(387)])
for nm, sl, lab in (("Mechanical", mech, "3.39"), ("Electrical", elec, "3.53")):
    m = ok[sl]
    (a_lo, a_hi), (b_lo, b_hi) = region(post[sl][m], zp[sl][m], 0.005 + 1e-9)
    print(f"   {nm}: mean in [{a_lo:.4f}, {a_hi:.4f}], SD in [{b_lo:.4f}, {b_hi:.4f}] reproduce all {int(m.sum())} claimed cells; recipe {lab} and 0.25")
(a_lo, a_hi), (b_lo, b_hi) = region(age, z[774:1161], 0.05 + 1e-9)
print(f"   Age: mean in [{a_lo:.4f}, {a_hi:.4f}], SD in [{b_lo:.4f}, {b_hi:.4f}]; recipe 20.5 and 0.59")
gen = np.concatenate([3.39 + 0.25 * z[202:404], 3.53 + 0.25 * z[808:993]])
print("   generated (unshifted) vs published post, per group:")
for nm, sl in (("Mechanical", mech), ("Electrical", elec)):
    print(f"   {nm:10s} generated mean {gen[sl].mean():.4f}, published mean {post[sl].mean():.4f} "
          f"(sum of the ten offsets in the group: {np.round((post - gen)[sl][~ok[sl]], 2).sum():.1f}); "
          f"SD generated {gen[sl].std(ddof=1):.3f}, published {post[sl].std(ddof=1):.3f}")
print("   the ten unclaimed cells (Sample No., published, generated, offset, z, pre-assessment):")
for i in UNMATCHED:
    print(f"     {i + 1:3d}  {post[i]:.2f}  {gen[i]:.4f}  {post[i] - gen[i]:+.2f}  z={zp[i]:+.2f}  pre {pre[i]:.2f}")
print(f"   published Post-assessment minimum {post.min():.2f}; generated minimum before the shifts {gen.min():.2f}")

print("\n6. Pre-assessment is related to Post-assessment and to a second stream window, but is not reproduced")
zn = np.concatenate([z[606:808], z[993:1178]])
print(f"   corr(Pre, Post) = {np.corrcoef(pre, post)[0, 1]:.3f}; Post - Pre: mean {imp.mean():.3f}, SD {imp.std(ddof=1):.3f}")
for nm, sl in (("Mechanical", mech), ("Electrical", elec)):
    m = np.array([abs(zn[i]) < 2.1 and i not in UNMATCHED for i in range(387)])[sl]
    A = np.vstack([np.ones(m.sum()), post[sl][m], zn[sl][m]]).T
    c = np.linalg.lstsq(A, pre[sl][m], rcond=None)[0]
    allres = pre[sl] - np.vstack([np.ones(sl.stop - sl.start), post[sl], zn[sl]]).T @ c
    dev = [(sl.start + k, allres[k], zn[sl][k]) for k in range(len(allres)) if abs(allres[k]) > 0.0135]
    print(f"   {nm}: Pre = {c[0]:+.3f} + {c[1]:.3f}*Post {c[2]:+.3f}*w, w = randn window starting at value {607 if sl == mech else 994}; "
          f"fitted on {int(m.sum())} rows with |w| < 2.1 that are not among the ten: residual SD {allres[m].std():.4f}, "
          f"max |residual| {np.abs(allres[m]).max():.3f} (an exact match needs <= 0.005)")
    print(f"      rows off by more than 0.0135 (Sample No., residual, w): "
          + "; ".join(f"{k + 1}, {r:+.3f}, {w:+.2f}" for k, r, w in dev))
print("   The relation is approximate and the larger deviations sit at large |w|, so Pre is not claimed.")

print("\n7. Scale granularity (paper, 3.6.1: twenty items, each scored on a five-point scale, 'the average score for all items')")
for nm, x in (("Pre", pre), ("Post", post)):
    print(f"   {nm}: {int((np.abs(x * 20 - np.round(x * 20)) < 1e-6).sum())} of 387 values are multiples of 0.05 "
          f"({len(set(x))} distinct values); the mean of twenty integer item scores is always a multiple of 0.05")
print(f"   range: Pre {pre.min():.2f}-{pre.max():.2f}, Post {post.min():.2f}-{post.max():.2f}")

print("\n8. Stream layout (0-based positions in rng(0); randn)")
print("   Post, Mechanical        202-403   (202 draws)")
print("   not matched             404-605   (202 draws)")
print("   window related to Pre   606-807   (202 draws)")
print("   Post, Electrical        808-992   (185 draws)")
print("   window related to Pre   993-1177  (185 draws)")
print("   Age (a separate rng(0)) 774-1160  (387 draws; overlaps the Electrical Post block)")
