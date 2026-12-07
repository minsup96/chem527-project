---
name: r-interval
description: Write the analysis.ipynb cell that computes R (observed SD / pooled reported error) with its bootstrap interval for every used element, for one reading of errpct. Use when asked for the R table, its intervals, or the 2-sigma version of the main result.
---

# R and its bootstrap interval for one reading of `errpct`

**Argument:** `$ARGUMENTS` is the name of one coverage-factor constant from the Parameters cell of `analysis.ipynb`: `ERRPCT_COVERAGE_FACTOR` (`errpct` read as a 1-sigma error) or `ALTERNATIVE_COVERAGE_FACTOR` (read as a 2-sigma error). If it is empty or any other name, stop and ask which one.

## Rules

1. Read `analysis.ipynb` first. Use only its own names: `replicates`, `elements_used`, `reported_sigma`, `ratio`, `bootstrap_interval`, `direction`, `N_RESAMPLES`, `CONFIDENCE_LEVEL`, `RANDOM_SEED`, and the constant named in the argument. Do not redefine any of them and add no new number. If a name is missing, stop and say which.
2. Use all 85 replicates. Drop no row, including the flagged row 71; see `AGENTS.md` on flagged points.
3. Make a new generator `rng_skill = np.random.default_rng(RANDOM_SEED)` inside the cell, and call `bootstrap_interval` once per element, in the order of `elements_used`. This repeats the draws of the First analysis cell, so the 1-sigma reading must reproduce that cell's table.
4. Build one table with one row per element, in the order of `elements_used`, and the columns `k` (the constant's value), `R`, `R_low`, `R_high` and `direction`. Print `R`, `R_low` and `R_high` rounded to 2 decimals.

## What to give

Give the cells in your reply only. Do not edit `analysis.ipynb`; the student adds the cells. Say where they go: the cell ID and heading of the cell they follow, which is directly before the `## Versions` cell and after any cell this skill gave earlier.

1. A markdown cell in the notebook's style, with **Purpose**, **Scientific choice** and **Expected output**. The scientific choice is the reading of `errpct`, which the data dictionary defines only as "Error of ... analysis, percent".
2. One code cell that follows the rules above.
3. Before the code, say what to check in its output:
   - For `ERRPCT_COVERAGE_FACTOR`: every value equals the First analysis table, for example Sr R = 0.91 with interval 0.78 to 1.03.
   - For `ALTERNATIVE_COVERAGE_FACTOR`: every R and both interval ends are 2 times the 1-sigma values, within 0.01 after rounding, because k only rescales the pooled reported error and the same resamples are drawn. Name each element whose `direction` differs from the 1-sigma table.
4. A parameter line: the constant and its value, `N_RESAMPLES`, `CONFIDENCE_LEVEL` and `RANDOM_SEED` as read from the notebook, and anything you took from outside this file.
