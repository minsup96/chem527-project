# 007: Check that the replicates are independent

- **Status:** done
- **Created:** 2026-11-21
- **Updated:** 2026-12-06
- **Due:** 2026-12-09

## Goal

`analysis.ipynb` has a figure of each used element's wt% against replicate number and a table of each element's lag-1 autocorrelation, with a criterion for keeping or rejecting independence that is set in the Parameters section before the result is read. A sentence below them states, with the numbers, whether independence is kept for each element and what that means for the R values, noting that the meaning of row order is not known. The notebook runs top to bottom after a kernel restart without errors.

## Progress log

- 2026-12-01: Chose how to judge independence before reading any result. The options were a fixed limit of ±1.96/√85 ≈ ±0.21, a permutation test, and a limit adjusted for seven elements (about ±0.29). I chose the permutation test because it was consistent with the bootstrap method as it builds the range from the data themselves by reshuffling and needs no normality. Added `AUTOCORRELATION_LAG = 1`, `N_PERMUTATIONS = 10000` and `INDEPENDENCE_LEVEL = 0.95` to the Parameters section, added the Figure 4 and lag-1 table cells to analysis.ipynb, and committed them as `529e000` before running them.
- 2026-12-01: Ran the notebook. All seven elements kept independence: the lag-1 autocorrelation ranged from -0.110 (Ce) to 0.177 (Ca), inside shuffled limits of about -0.22 and 0.20; Ca was closest to its upper limit (0.177 against 0.195). In Figure 4 no element showed a common trend or step; by eye, Sr scattered more widely after about replicate 60, and Ca and P sat slightly below their means in the first 15 rows, but these were not tested.
- 2026-12-06: Moved the due date from 2026-12-02 to 2026-12-09 to match final due date. Added one sentence below Figure 4 and one below the lag-1 table in analysis.ipynb, and reran the notebook from a kernel restart without errors.

## Outcome

For all seven elements the lag-1 autocorrelation lay inside the central 95 % of 10,000 shuffled orders (-0.110 for Ce to 0.177 for Ca), so the independence assumption of the bootstrap was kept and R and its intervals are used unchanged; the R above 1 for Ce, Ca, P, S and F (1.45 to 2.70) is not explained by lag-1 correlation in file order. This does not prove independence: the data do not say that file order is measurement order, a lag-1 test does not detect a change in spread such as the one seen by eye for Sr, and the seven tests were not adjusted for each other.
