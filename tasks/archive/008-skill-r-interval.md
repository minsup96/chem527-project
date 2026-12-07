# 008: A skill for R and its bootstrap interval

- **Status:** done
- **Created:** 2026-12-06
- **Updated:** 2026-12-06
- **Due:** 2026-12-09

## Goal

`.claude/skills/r-interval/SKILL.md` writes the cell that computes R and its bootstrap interval for every used element for one reading of `errpct`. Run on the 1-sigma reading, it reproduces the First analysis table (Sr R = 0.91, 0.78 to 1.03); run on the 2-sigma reading, its cell is added to analysis.ipynb with its output, and the notebook runs top to bottom after a kernel restart.

## Progress log

- 2026-12-06: Chose R and its bootstrap interval as the repeated step, because the notebook computes it for seven elements and again without row 71, and running it with k = 2 shows the actual 2-sigma intervals instead of only the predicted R values, which makes the result more credible.
- 2026-12-06: Ran /r-interval ERRPCT_COVERAGE_FACTOR in the new chat; the assistant inserted the 1σ cell into the notebook without permission. Therefore, `SKILL.md` was edited to give the cells only in the reply and say where to insert them, without directly editing the notebook. The 1-sigma cell reproduced the First analysis table for all seven elements (for example Sr R = 0.91, 0.78 to 1.03).
- 2026-12-06: Ran /r-interval ALTERNATIVE_COVERAGE_FACTOR in the new chat; the assistant successfully gave the cell and location suggestion with edited `SKILL.md`. The result showed R equal to R_if_2sigma and had two times larger interval than 1-sigma. Both Sr (1.57 to 2.07) and Na (1.98 to 2.75) moved from "contains 1" to "above 1", therefore all seven elements became "above 1" at 2-sigma. Two explanation sentences were inserted, and the notebook ran without an error (1-14).

## Outcome

- The cell written by `SKILL.md` calculated and generated table for R intervals on each element in both 1-sigma and 2-sigma. The 1-sigma run reproduced the first analysis table (Sr R = 0.91, 0.78 to 1.03). In 2-sigma, all seven elements had "above 1", therefore Ce, Ca, P, S, and F had larger scatter under either the 1-sigma or the 2-sigma reading, while Sr and Na depend on the definition of `errpct`.