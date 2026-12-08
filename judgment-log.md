# Judgment log: Minsup So

## How I used AI in this project

The project was done using VS Code, with Claude code assistant. The basic rule for AI was set by AGENTS.md provided by the course instructor. In this project, the Claude code assistant wrote most of the writings and texts (code cells, SKILL.md, drafts for the explanation and conclusion, etc.) in the project. I selected the raw data, asked questions to the assistant, and made decisions for the direction of the projects (using bootstrap and permutation test, not excluding row 71, assumption on 1-sigma, etc.). I wrote judgement log with only cited numbers and facts provided and checked by AI, but task progress log and additional rules in AGENTS.md added during the project progression were influenced by assistant's suggestions. Assistant's output and calculation was checked by comparing the notebook data output (1-sigma and 2-sigma table comparison, chi-squared interval comparison) and checking the raw data (row 71) before get finalized in the project.

## Entries

### Nov 19: Switching into bootstrap method

- **What the assistant suggested:** From the original Chi-square interval, the assistant suggested to switch into bootstrap as the bootstrap method was included in the course materials.
- **What I did:** I accepted the suggestion and kept Chi-square as a check.
- **Why, from my data:** In First analysis section table, Na changed from 1.04 (above 1) for Chi-square(R_chi2_low) to 0.99 (contains 1) for bootstrap(R_low) while other elements also had their low end decreased but remained in same direction.  

### Nov 19: Not excluding row 71

- **What the assistant suggested:** For the row 71 (flagged row), the assistant suggested multiple options for whether to drop the flagged row from the analysis.
- **What I did:** I checked the original CSV and confirmed the line data and accepted one of the option that assistant suggested (keep everything and show the dropped row-result only as a sensitivity).
- **Why, from my data:** The z value in row 71 was S −3.9, F −2.8, Sr 2.77, Ca 1.77, P 1.66, Na 0.37, Ce −0.54. If the row 71 was excluded, the direction for Sr would become "under 1" from "including 1" (from R=0.91 to 0.88). However, even |z| value was larger than 3.5 in S, the statistical distance alone was not enough for excluding a measurement, and the data had no record of an analysis fault. Also, the main result was not changed (S remained over 1, 1.64 → 1.49) regardless of row 71.

### Dec 1: Choosing permutation test for independence check

- **What the assistant suggested:** The assistant suggested to check the independence of the 85 replicates data, and proposed options for the independence check. Also, the assistant suggested to set and commit the criterion before the result was read.
- **What I did:** I accepted the suggestion and chose permutation test from the options, because it was consistent with the bootstrap method that resamples/reshuffles the data themselves and has no normality assumption. I committed the criterion before running the cell; commit 529e000
- **Why, from my data:** The lag-1 autocorrelation (r_lag) result was Ce -0.110 ~ Ca 0.177. Therefore, all seven elements were kept as they fall between the limits (shuffled_low, shuffled_high) and no lag-1 autocorrelation was found in file order.  

### Dec 6: Making SKILL.md

- **What the assistant suggested:** The assistant suggested to make SKILL.md for R and interval calculation. At the first run, the assistant added a cell and code without permission.
- **What I did:** I accepted the first suggestion and requested SKILL.md to see the actual interval of 2-sigma results. After the first run, I asked to edit SKILL.md to give code and location suggestion only in the chat.
- **Why, from my data:** I checked SKILL.md output on a known answer in 1-sigma First analysis table, and intervals of all seven elements matched with the original answer. For 2-sigma intervals, Sr (1.83, 1.57 to 2.07) and Na (2.39, 1.98 to 2.75) moved from "contains 1" to "above 1". The new R result matched with R_if_2sigma, and each end of the intervals were double of 1-sigma within 0.01.