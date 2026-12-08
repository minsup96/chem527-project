# 009: Write the conclusion and make the visual summary

- **Status:** done
- **Created:** 2026-12-08
- **Updated:** 2026-12-08
- **Due:** 2026-12-09

## Goal

The last markdown cell of `analysis.ipynb` states the result with its uncertainty, interprets it against the chemistry, checks it with a second method, and states its limits. A one-page `visual-summary.pdf` gives the question and the finding in its first two lines, with at most three figures, every number taken from the notebook's output. The notebook runs top to bottom after a kernel restart without errors.

## Progress log

- 2026-12-08: Added the Conclusion cell before `## Versions`, with Answer, Interpretation, Limits and So what. The Answer gives R from 1.45 (Ce) to 2.70 (F) with bootstrap intervals above 1 for Ce, Ca, P, S and F, Sr (0.91, 0.78 to 1.03) and Na (1.19, 0.99 to 1.37) containing 1, and every interval above 1 when `errpct` is read as 2-sigma. For the Interpretation, the Spearman correlation of `errpct` against the measured value (−0.87 to −0.98) was read as consistent with an X-ray counting error, cited to Goldstein et al. (2018) and not tested in the notebook, because the X-ray counting error was not proposed before the result. The untested point was added to Limits to be consistent with original plan. Narrowed the claim that a small reported error, not a large scatter, gives the high R to Ca and P (RSD 1.87 % and 1.67 %), because F has an RSD of 9.77 %. Committed as `89fa71f`.
- 2026-12-08: Added a "Check with a second method" paragraph to the Conclusion: the chi-square interval gives the same direction as the bootstrap for six of seven elements, and only Na differs (chi-square 1.04 to 1.40, above 1; bootstrap 0.99 to 1.37, contains 1), so Na is a borderline case. Wrote the Dec 1 and Dec 6 judgment-log entries and the paragraph on how I used AI. Committed as `61078a3`.
- 2026-12-08: Made the visual summary. Chose to draw it with a separate script, `visual_summary.py`, that reads tables saved by a new notebook cell to `output/` (not committed), instead of drawing it inside the notebook, because the summary only restates what the notebook already shows, so I did not want it inside the notebook's flow. Figure A shows R with its 95 % bootstrap interval under the 1-sigma and 2-sigma readings; Figure B shows `errpct` against the measured value for F (Spearman −0.98) and Sr (−0.95), after P and Ca were dropped because their `errpct` takes only 4 and 5 distinct values. Reran the notebook from a kernel restart (cells 1 to 15, no errors), ran `uv run python visual_summary.py`, and committed `visual-summary.pdf` as `78eeafa`.

## Outcome

The Conclusion answers the question with its uncertainty: read as 1-sigma, `errpct` understates the replicate scatter of Ce, Ca, P, S and F (R 1.45 to 2.70, intervals above 1) and matches Sr and Na; read as 2-sigma, all seven lie above 1. A chi-square interval agrees except for Na, which sits at the boundary under either method. `visual-summary.pdf` shows the same result on one page, drawn from tables the notebook writes, so no number on it was copied by hand.
