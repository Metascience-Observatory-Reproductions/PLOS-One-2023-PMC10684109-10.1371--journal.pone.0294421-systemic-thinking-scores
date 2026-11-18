# Reproducing data in "Individual sustainability competence development in engineering education: Community interaction open-source learning" with a random number generator

## Summary

- **What is reproduced.** 764 cells of the paper's supplementary spreadsheet (S1 Data, sheet
  "Systematic Thinking Assesment"): all 387 participant ages (column `Age`) and 377 of the 387
  `Post-assessment` scores, to every printed digit.
- **The recipe.** MATLAB `rng(0)` and `randn`: `Age = 20.5 + 0.59*randn(387,1)`, and
  `Post-assessment = 3.39 + 0.25*randn` for the 202 Mechanical students and `3.53 + 0.25*randn`
  for the 185 Electrical students. The means and the age SD are the values the paper prints in its
  text and in Table 3.
- **What the paper says.** The sheet holds the study's participants' ages and their "systemic
  thinking" assessment scores from a questionnaire (a 20-item self-report scale). The paper does
  not say that any values were simulated.
- **Ten scores are shifted.** The other ten Post-assessment scores equal the generated value plus
  a constant (0.6, 0.7 or 1.0). With the shifts, the group means equal the paper's 3.39 and 3.53;
  without them they are 3.367 and 3.510.
- **Not reproduced.** The `Pre-assessment` column follows `Post-assessment` and a second stretch
  of the same stream to within 0.014, but not at the printed precision.

## Paper

Hangyang Li, Zhiliang Huang, Tongguang Yang, Wenfang Zhang, Mingjie Chen, Zehai Li, Ke Ren.
"Individual sustainability competence development in engineering education: Community interaction
open-source learning." *PLOS ONE* 18(11), e0294421 (2023).
[doi:10.1371/journal.pone.0294421](https://doi.org/10.1371/journal.pone.0294421) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC10684109).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The paper evaluates a "community interaction open-source learning framework" in a finite element
analysis course. The spreadsheet is the paper's only supplement ("S1 Data (XLS)"). Its first
sheet has one row per student: `Sample No.`, `Major`, `Gender`, an unnamed column (1 or 2),
`Teacher` (1#-16#), `Experience` (the teacher's years of teaching experience, constant within a
teacher), `Age`, `Pre-assessment` and `Post-assessment`. `systematic_thinking_assessment.csv`
transcribes it. What the paper says about these values:

> "A total of 387 participants were third-year undergraduates from ten teaching classes. Six
> classes were majoring in mechanical engineering, with 202 students (52.2%). And four classes
> were majoring in electrical majors, with 185 students (48.8%)." ... "The mean age of the
> participants was 20.5 years, with a standard deviation of 0.59 years." (3.2 Courses and participants)

> "The participants’ systemic thinking was assessed before and after the course experiment, and
> the results were considered pre- and post-assessment data." (3.6 Data collection)

> "The response to each item was scored on a five-point scale, and the average score for all items
> was used to measure the participants’ systemic thinking." (3.6.1 Systemic thinking assessment)

> "The participants’ mean score improved from 2.83 in the pre-assessment to 3.46 in the
> post-assessment, an improvement of 22.3%." (4.1 Systemic thinking assessment results; Table 3
> gives post means 3.39 for the mechanical and 3.53 for the electrical group)

> "All relevant data are within the paper and its Supporting Information files." (Data availability)

## Finding

```matlab
% Age (column G of the sheet)
rng(0); randn(774,1);
Age = 20.5 + 0.59*randn(387,1);               % rounded to 1 decimal

% Post-assessment (column I)
rng(0); randn(202,1);
Post_mech = 3.39 + 0.25*randn(202,1);         % rows 2-203, Mechanical
randn(404,1);                                 % 404 draws, not matched
Post_elec = 3.53 + 0.25*randn(185,1);         % rows 204-388, Electrical
% rounded to 2 decimals
```

- **Distributions.** Normal, with the means printed in the paper (age 20.5; post-assessment 3.39
  and 3.53) and the age SD 0.59 the paper prints. The post-assessment SD, 0.25, is not stated in
  the paper. The feasible region of each parameter is a few thousandths wide and contains these
  values (`checks.py`, check 5).
- **Two programs.** The Age block (draws 775-1161) overlaps the Electrical Post block (draws
  809-993), so the two columns come from separate runs seeded with `rng(0)`. The Post blocks
  follow one another with 404 unmatched draws between them.
- **Ten shifted scores.** Ten Post-assessment cells do not equal the generated value (table below).
  Each equals it plus 1.0 (six cells), 0.6 (three cells) or 0.7 (one cell), and all ten printed
  values lie between 3.63 and 3.83.
- **Not described as simulated.** The paper presents the scores as participants' questionnaire
  results.

Run `python replay.py` (NumPy, plus MATLAB's exported `randn` values). It writes `compare.csv` and
prints, as its last line:

```
764 of 764 claimed cells (Age 387; Post-assessment 377, ten cells not claimed) reproduced at the printed precision.
```

`replay.m` (MATLAB or Octave) prints the same line.

## Published vs generated values

`Age` and `Post-assessment` as printed in the sheet and as generated (rounded to the printed
precision); `compare.csv` has all 387 rows, the exact generated values and the differences. In rows
1-387 the two columns are identical except for the ten Post-assessment cells below.

<table>
  <thead>
    <tr><th rowspan="2">Sample No.</th><th colspan="2">Age</th><th colspan="2">Post-assessment</th></tr>
    <tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>20.0</td><td>20.0</td><td>3.63</td><td>3.63</td></tr>
    <tr><td>2</td><td>19.6</td><td>19.6</td><td>3.47</td><td>3.47</td></tr>
    <tr><td>3</td><td>20.6</td><td>20.6</td><td>3.42</td><td>3.42</td></tr>
    <tr><td>4</td><td>20.5</td><td>20.5</td><td>3.52</td><td>3.52</td></tr>
    <tr><td>5</td><td>21.2</td><td>21.2</td><td>3.46</td><td>3.46</td></tr>
    <tr><td colspan="5">&hellip;</td></tr>
    <tr><td>201</td><td>21.0</td><td>21.0</td><td>3.02</td><td>3.02</td></tr>
    <tr><td>202</td><td>20.7</td><td>20.7</td><td>3.13</td><td>3.13</td></tr>
    <tr><td>203</td><td>20.5</td><td>20.5</td><td>3.38</td><td>3.38</td></tr>
    <tr><td>204</td><td>20.7</td><td>20.7</td><td>3.38</td><td>3.38</td></tr>
    <tr><td colspan="5">&hellip;</td></tr>
    <tr><td>386</td><td>20.0</td><td>20.0</td><td>3.27</td><td>3.27</td></tr>
    <tr><td>387</td><td>20.2</td><td>20.2</td><td>3.69</td><td>3.69</td></tr>
  </tbody>
</table>

The ten Post-assessment cells that are not claimed (generated value unrounded, offset = published
minus generated):

<table>
  <thead><tr><th>Sample No.</th><th>published</th><th>generated</th><th>offset</th></tr></thead>
  <tbody>
    <tr><td>36</td><td>3.63</td><td>2.6327</td><td>+1.00</td></tr>
    <tr><td>56</td><td>3.83</td><td>2.8254</td><td>+1.00</td></tr>
    <tr><td>95</td><td>3.77</td><td>2.7684</td><td>+1.00</td></tr>
    <tr><td>98</td><td>3.81</td><td>2.8102</td><td>+1.00</td></tr>
    <tr><td>137</td><td>3.77</td><td>2.7658</td><td>+1.00</td></tr>
    <tr><td>218</td><td>3.67</td><td>3.0685</td><td>+0.60</td></tr>
    <tr><td>234</td><td>3.67</td><td>3.0728</td><td>+0.60</td></tr>
    <tr><td>240</td><td>3.76</td><td>2.7618</td><td>+1.00</td></tr>
    <tr><td>283</td><td>3.63</td><td>3.0320</td><td>+0.60</td></tr>
    <tr><td>384</td><td>3.79</td><td>3.0879</td><td>+0.70</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **Sizes.** 387 rows: 202 Mechanical (teachers 1#-8#, the first 202 rows) and 185 Electrical
   (teachers 9#-16#); 322 Male and 65 Female, as the paper states.
2. **Group means in Table 3.** The published Post-assessment means (3.39, 3.53) equal the recipe's
   means, but only because of the ten shifts: the unshifted generated means are 3.367 and 3.510
   (check 5). The shifts add 5.0 and 3.5 to the group sums.
3. **Other Table 3 numbers do not follow from the sheet.** Pre-assessment means are 2.75 for Mechanical
   (Table 3: 2.77) and 2.82 overall (Table 3: 2.83); Electrical, 2.89, matches. Increases are 23.3%, 22.1% and 22.7%
   (Table 3: 22.4%, 22.1%, 22.3%). Cohen's d with pooled SD is 3.00, 2.86 and 2.79 (Table 3: 2.30,
   2.47, 2.38) (check 3).
4. **Gender and experience.** The male-female comparison of improvement gives p = 0.43 (paper:
   P = 0.12). The correlation of teacher experience with improvement is 0.081 per student (paper:
   0.071) and 0.398 per teacher. The 16 teachers' mean experience is 6.50, as the paper states (check 4).
5. **Scale granularity.** The paper says each score is the average of twenty items on a five-point
   scale, which gives multiples of 0.05. 75 of 387 Pre-assessment and 69 of 387 Post-assessment
   values are multiples of 0.05, about the 20% expected of two-decimal values (check 7).

## Not explained

- **Pre-assessment (387 values).** Pre-assessment correlates 0.974 with Post-assessment.
  On 192 Mechanical and 172 Electrical rows it equals `c0 + c1*Post + c2*w` with `c1` about 0.81-0.82,
  `c2` about -0.04 to -0.05 and `w` the `randn` values that start at value 607 (Mechanical) or 994
  (Electrical), with a residual SD of about 0.004, but the largest residual is 0.014, above the
  0.005 an exact match needs, and rows with large |`w`| deviate by 0.2 (check 6). `rngdetect screen`
  finds no single-window match for the column (`screen/`, 0 hits). A formula with further terms or
  steps that we did not identify may explain it.
- **The ten shifted Post-assessment scores.** We could not find a rule for the offsets (1.0, 0.6,
  0.7). They are not a threshold on the generated value: two unshifted Electrical scores (Sample No.
  250 and 309) are as low as 2.98. They raise the group means to the Table 3 values, which may
  be their purpose, but we could not verify this.
- **The 202 draws at positions 404-605** and the draws before the first block.
- **`Experience`.** 16 values, one per teacher; `rngdetect screen` finds no generator for them
  (`screen/`, 0 hits).
- **Other sheets** (Professional Skill Exam, Course Reflection) hold pass/fail and 0/1 values and were not tested.
- **The paper's other tables** (Tables 3, 4, 6) were compared only where the sheet holds the
  inputs (observation 3).

## Open checks

- Run `replay.m` in MATLAB itself to confirm that `randn` gives `matlab_randn_seed0.csv`.
- Ask what S1 Data contains, and whether it is the questionnaire data behind Table 3; the paper
  does not describe the file, and the ten shifted cells and the Table 3 differences are unexplained.
- An earlier version (thesis, preprint, conference paper) was searched for once on the web and not found.

## Technical notes

- **The stream.** MATLAB's `randn` is a ziggurat transform of the Mersenne Twister stream and has
  no NumPy or Octave equivalent. `matlab_randn_seed0.csv` holds the first 1,200 values of
  `rng(0); randn(1200,1)`, exported from MATLAB R2026b (Update 1). `replay.py` and, under Octave,
  `replay.m` read them. Under MATLAB, `replay.m` calls `randn` and checks it against the file.
  `rng(0)` is the Mersenne Twister seeded with 5489.
- **Positions.** The detector counts 0-based positions: 774 (Age), 202 and 808 (Post). The values
  above are 1-based, so Age is `randn` value 775.
- **R.** The paper does not name its software for data generation; there is no `replay.R`.
  but cannot replay MATLAB `randn`; the replay is the top-level `replay.py` and `replay.m`. The
  ten shifted cells interrupt the Post column, so the screen reports it as eight shorter blocks.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pone.0294421.s001.xls [Systematic Thinking Assesment], column 'Age' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 774–1160 | — of 387 |
| F1B2 | pone.0294421.s001.xls [Systematic Thinking Assesment], column 'Post-assessment' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 889–988 | — of 100 |
| F1B3 | pone.0294421.s001.xls [Systematic Thinking Assesment], column 'Post-assessment' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 339–403 | — of 65 |
| F1B4 | pone.0294421.s001.xls [Systematic Thinking Assesment], column 'Post-assessment' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 846–887 | — of 42 |
| F1B5 | pone.0294421.s001.xls [Systematic Thinking Assesment], column 'Post-assessment' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 258–295 | — of 38 |
| F1B6 | pone.0294421.s001.xls [Systematic Thinking Assesment], column 'Post-assessment' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 300–337 | — of 38 |
| F1B7 | pone.0294421.s001.xls [Systematic Thinking Assesment], column 'Post-assessment' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 202–236 | — of 35 |
| F1B8 | pone.0294421.s001.xls [Systematic Thinking Assesment], column 'Post-assessment' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 238–256 | — of 19 |
| F1B9 | pone.0294421.s001.xls [Systematic Thinking Assesment], column 'Post-assessment' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 824–838 | — of 15 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `systematic_thinking_assessment.csv` | the first sheet of S1 Data, 387 rows (the blank header is named `unnamed`) |
| `replay.py` | regenerates `Age` and `Post-assessment` and writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m` | the same recipe in MATLAB; also runs in GNU Octave |
| `matlab_randn_seed0.csv` | first 1,200 values of MATLAB `rng(0); randn(1200,1)` (R2026b) |
| `checks.py` | the supporting observations |
| `compare.csv` | published, generated and difference for every Age and Post-assessment cell |
| `screen/` | `rngdetect screen` runs on `Pre-assessment` and `Experience` (0 hits) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "Z.L.Huang No.2022JGYB212 Project of Hunan Provincial Degree and Postgraduate Teaching Reform of China The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript. J.L.Deng No.XSP22YBC053 Project of Hunan Provincial Social Science Achievement Review Committee of China The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
