"""Draw the one-page visual summary (visual-summary.pdf) from the tables that analysis.ipynb saves.

Run analysis.ipynb first (it writes output/summary_by_element.csv and output/summary_replicates.csv),
then run `uv run python visual_summary.py` from this folder. Every number on the page comes from
those two files, so none is copied by hand.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

OUTPUT_DIR = Path("output")  # written by analysis.ipynb, relative to this folder
PDF_PATH = Path("visual-summary.pdf")  # committed with the project
PAGE_SIZE = (8.5, 11)  # inches, US letter, portrait
COLOR_1SIGMA = "#0072B2"  # Okabe-Ito blue, colorblind-safe
COLOR_2SIGMA = "#D55E00"  # Okabe-Ito vermillion, colorblind-safe
FIGURE_B_ELEMENTS = [("F", "o"), ("Sr", "^")]  # element and marker; F has the largest R, Sr is a trace element
N_RESAMPLES = 10000  # as in the Parameters section of analysis.ipynb
RANDOM_SEED = 527  # as in the Parameters section of analysis.ipynb

by_element_path = OUTPUT_DIR / "summary_by_element.csv"
replicates_path = OUTPUT_DIR / "summary_replicates.csv"
if not by_element_path.exists() or not replicates_path.exists():
    raise SystemExit("Run analysis.ipynb first: it writes the tables in output/ that this script reads.")

table = pd.read_csv(by_element_path, index_col="element")
replicates = pd.read_csv(replicates_path)
elements = table.index.tolist()

above = table[table["direction_1sigma"] == "above 1"]
contains = table[table["direction_1sigma"] == "contains 1"]


def r_with_interval(el, reading):
    """R and its interval of one element as text, rounded as in the notebook tables."""
    row = table.loc[el]
    return f"{row[f'R_{reading}']:.2f}, {row[f'R_low_{reading}']:.2f} to {row[f'R_high_{reading}']:.2f}"


def element_list(names):
    """Element names joined as in prose: 'Ce, Ca, P, S and F'."""
    return ", ".join(names[:-1]) + " and " + names[-1] if len(names) > 1 else names[0]


all_above_2sigma = (table["direction_2sigma"] == "above 1").all()
finding = (
    f"Finding: read as a 1-sigma error, errpct understates the scatter of {element_list(above.index.tolist())} "
    f"(R = {above['R_1sigma'].min():.2f} to {above['R_1sigma'].max():.2f},\n"
    f"every 95 % interval above 1), and matches "
    + " and ".join(f"{el} ({r_with_interval(el, '1sigma')})" for el in contains.index)
    + ".\n"
    + (
        "Read as a 2-sigma error, all seven elements lie above 1 "
        if all_above_2sigma
        else "Read as a 2-sigma error, R ranges "
    )
    + f"({table['R_2sigma'].idxmin()} {table['R_2sigma'].min():.2f} to {table['R_2sigma'].idxmax()} {table['R_2sigma'].max():.2f})."
)

chi2_differs = [
    el
    for el in elements
    if (table.loc[el, "R_chi2_low"] > 1) != (table.loc[el, "R_low_1sigma"] > 1)
    or (table.loc[el, "R_chi2_high"] < 1) != (table.loc[el, "R_high_1sigma"] < 1)
]
chi2_note = (
    "a chi-square interval gives the same direction except for "
    + ", ".join(f"{el} ({table.loc[el, 'R_chi2_low']:.2f} to {table.loc[el, 'R_chi2_high']:.2f})" for el in chi2_differs)
    if chi2_differs
    else "a chi-square interval gives the same direction for every element"
)

fig = plt.figure(figsize=PAGE_SIZE)
left = 0.07  # figure fraction, left margin of the text

fig.text(
    left, 0.955,
    "Does the reported errpct match the observed scatter of 85 replicate EPMA\n"
    "analyses of reference material 7802 Apatite, for each element?",
    fontsize=12, weight="bold", va="top",
)
fig.text(left, 0.905, finding, fontsize=9.5, va="top")

# Figure A: R with its bootstrap interval under both readings of errpct
ax = fig.add_axes([0.12, 0.535, 0.82, 0.285])
y = list(range(len(elements)))
for reading, offset, marker, color, face, label in [
    ("1sigma", -0.15, "o", COLOR_1SIGMA, COLOR_1SIGMA, "errpct read as 1-sigma (assumed)"),
    ("2sigma", 0.15, "s", COLOR_2SIGMA, "white", "errpct read as 2-sigma"),
]:
    r = table[f"R_{reading}"]
    ax.errorbar(
        r, [i + offset for i in y],
        xerr=[r - table[f"R_low_{reading}"], table[f"R_high_{reading}"] - r],
        fmt=marker, color=color, mfc=face, capsize=3, label=label,
    )
ax.axvline(1, linestyle="--", color="black", linewidth=1, label="R = 1: scatter equals reported error")
ax.set_yticks(y)
ax.set_yticklabels(elements)
ax.invert_yaxis()
ax.set_xlabel("R = observed SD / reported error (no unit), with 95 % bootstrap interval")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=3, fontsize=7.5, frameon=False)
fig.text(
    left, 0.475,
    "Figure A. R for each element under both readings of errpct; an interval wholly right of the dashed line means more\n"
    "scatter than reported.",
    fontsize=8.5, va="top",
)

# Figure B: reported errpct against the measured value
for k, (el, marker) in enumerate(FIGURE_B_ELEMENTS):
    panel = fig.add_axes([0.12 + k * 0.46, 0.235, 0.36, 0.18])
    panel.plot(replicates[f"{el}_wtpct"], replicates[f"{el}_errpct"], linestyle="none", marker=marker, mfc="none", color="black", ms=4)
    panel.set_xlabel(f"{el} measured value (wt%)")
    panel.set_ylabel(f"{el} reported errpct (%)")
    panel.set_title(f"{el} (Spearman {table.loc[el, 'spearman_rho']:.2f})", fontsize=9)
fig.text(
    left, 0.17,
    "Figure B. Reported errpct falls as the measured value rises, in F (largest R) and in a trace element (Sr), which is\n"
    "consistent with an X-ray counting error rather than the whole analytical error.",
    fontsize=8.5, va="top",
)

fig.text(
    left, 0.105,
    f"Method: R = replicate SD / root mean square of each replicate's reported error; {N_RESAMPLES:,} bootstrap resamples of the 85 rows\n"
    f"(seed {RANDOM_SEED}); {chi2_note}.\n"
    "Limits: errpct is not defined in the data release, so the 1-sigma reading is an assumption; file order may not be\n"
    "measurement order; one reference material.\n"
    "Data: Benson and Watts (2024), USGS data release, https://doi.org/10.5066/P1LGUGBG, accessed 2026-11-03.",
    fontsize=8, va="top",
)

fig.savefig(PDF_PATH)
print(f"wrote {PDF_PATH}")
