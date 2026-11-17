
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.patches import Patch

# ==========================================
# 1. FONT SETTINGS
# ==========================================

available_fonts = {f.name for f in fm.fontManager.ttflist}

if "Times New Roman" in available_fonts:
    selected_font = "Times New Roman"
elif "Liberation Serif" in available_fonts:
    selected_font = "Liberation Serif"
else:
    selected_font = "DejaVu Serif"

plt.rcParams.update({
    "font.family": selected_font,
    "font.size": 11,
    "axes.unicode_minus": False
})

print("Using font:", selected_font)

# ==========================================
# 2. LOAD WHO DATASET
# ==========================================

df = pd.read_excel(
    "WHO_Health_Inequality.xlsx",
    sheet_name="Data",
    usecols=[
        "setting",
        "date",
        "indicator_abbr",
        "dimension",
        "subgroup",
        "estimate",
        "whoreg6"
    ]
)

df["date"] = pd.to_numeric(
    df["date"], errors="coerce"
)

df["estimate"] = pd.to_numeric(
    df["estimate"], errors="coerce"
)

# ==========================================
# 3. FILTER PREMATURE NCD MORTALITY
# ==========================================

ncd = df[
    (df["indicator_abbr"] == "NCDMORT3070") &
    (df["dimension"] == "Sex") &
    (df["subgroup"].isin(["Female", "Male"]))
].copy()

# Standardize region names
ncd["whoreg6"] = ncd["whoreg6"].replace({
    "Africa": "African",
    "Europe": "European"
})

regions = [
    "African",
    "Americas",
    "Eastern Mediterranean",
    "European",
    "South-East Asia",
    "Western Pacific"
]

ncd = ncd[
    ncd["whoreg6"].isin(regions)
].dropna(
    subset=["setting", "date", "estimate"]
)

if ncd.empty:
    raise ValueError(
        "No observations found for NCDMORT3070."
    )

# ==========================================
# 4. SELECT LATEST COMPARABLE YEAR
# ==========================================

keys = ["setting", "whoreg6", "date", "subgroup"]

if ncd.duplicated(keys).any():
    raise ValueError(
        "Duplicate country/year/sex records found."
    )

# Keep countries with both female and male estimates
paired = ncd.pivot(
    index=["setting", "whoreg6", "date"],
    columns="subgroup",
    values="estimate"
).dropna(
    subset=["Female", "Male"]
).reset_index()

# Find latest year with all six regions
coverage = paired.groupby("date")["whoreg6"].nunique()

valid_years = coverage[
    coverage == len(regions)
].index

if len(valid_years) == 0:
    raise ValueError(
        "No year contains complete regional coverage."
    )

latest_year = int(max(valid_years))

paired = paired[
    paired["date"] == latest_year
].copy()

print("Year selected:", latest_year)
print("Countries included:", paired["setting"].nunique())

# ==========================================
# 5. CALCULATE REGIONAL MEDIANS
# ==========================================

regional = (
    paired.groupby("whoreg6")[["Female", "Male"]]
    .median()
)

# Rank regions using average of the two medians
regional["ranking_value"] = (
    regional["Female"] + regional["Male"]
) / 2

regional = regional.sort_values(
    "ranking_value",
    ascending=False
)

region_order = regional.index.tolist()

print("\nRegional median mortality risks:")
display(regional[["Female", "Male"]].round(1))

# ==========================================
# 6. FIND REGIONS TO HIGHLIGHT
# ==========================================

# Highest female mortality risk
female_highest = regional["Female"].idxmax()
female_max = regional["Female"].max()

# Highest male mortality risk
male_highest = regional["Male"].idxmax()
male_max = regional["Male"].max()

# Automatically highlight these regions
highlight_regions = {
    female_highest,
    male_highest
}

print("\nHighlighted regions:", highlight_regions)

# ==========================================
# 7. UNC COLOR PALETTE
# ==========================================

carolina_blue = "#4B9CD3"  # Female
navy = "#13294B"           # Male

female_grey = "#D4D8DD"
male_grey = "#A6ADB5"

text_color = "#262626"
secondary_color = "#666666"
grid_color = "#E5E5E5"

# ==========================================
# 8. CREATE VISUALIZATION
# ==========================================

fig, ax = plt.subplots(figsize=(14, 8))

fig.patch.set_facecolor("white")
ax.set_facecolor("white")

y = np.arange(len(region_order))
bar_height = 0.34

female_values = regional["Female"].values
male_values = regional["Male"].values

# Assign highlighted colors
female_colors = [
    carolina_blue if region in highlight_regions
    else female_grey
    for region in region_order
]

male_colors = [
    navy if region in highlight_regions
    else male_grey
    for region in region_order
]

# ------------------------------------------
# FEMALE BARS
# ------------------------------------------

female_bars = ax.barh(
    y - bar_height / 2,
    female_values,
    height=bar_height,
    color=female_colors,
    zorder=3
)

# ------------------------------------------
# MALE BARS
# ------------------------------------------

male_bars = ax.barh(
    y + bar_height / 2,
    male_values,
    height=bar_height,
    color=male_colors,
    zorder=3
)

# ==========================================
# 9. PERCENTAGE LABELS
# ==========================================

for bars in [female_bars, male_bars]:

    for i, bar in enumerate(bars):

        width = bar.get_width()

        is_highlighted = (
            region_order[i] in highlight_regions
        )

        ax.text(
            width + 0.35,
            bar.get_y() + bar.get_height() / 2,
            f"{width:.1f}%",
            va="center",
            ha="left",
            fontsize=11,
            fontweight=(
                "bold" if is_highlighted
                else "normal"
            ),
            color=(
                navy if is_highlighted
                else "#777777"
            )
        )

# ==========================================
# 10. AXES AND FORMATTING
# ==========================================

ax.set_yticks(y)

ax.set_yticklabels(
    region_order,
    fontsize=11,
    color=text_color
)

# Highest-ranked region at top
ax.invert_yaxis()

ax.set_xlabel(
    "Probability of Premature NCD Death (%)",
    fontsize=11,
    labelpad=12,
    color=text_color
)

ax.set_ylabel("")

ax.set_xlim(
    0,
    max(
        female_values.max(),
        male_values.max()
    ) * 1.20
)

# Light gridlines
ax.grid(
    axis="x",
    color=grid_color,
    linewidth=0.8
)

ax.set_axisbelow(True)

# Remove borders
for spine in ax.spines.values():
    spine.set_visible(False)

ax.tick_params(
    axis="both",
    length=0,
    labelsize=10
)

ax.tick_params(
    axis="y",
    pad=12
)

# ==========================================
# 11. PROFESSIONAL TITLE
# ==========================================

fig.text(
    0.06, 0.965,
    "How Does Premature NCD Mortality Risk "
    "Differ Across WHO Regions?",
    fontsize=18,
    fontweight="bold",
    color=text_color,
    ha="left",
    va="top"
)

# ==========================================
# 12. FINDING-DRIVEN SUBTITLE
# ==========================================

subtitle = (
    f"In {latest_year}, the highest median male "
    f"risk was {male_max:.1f}% in the "
    f"{male_highest} region, while the highest "
    f"female risk was {female_max:.1f}% "
    f"in the {female_highest} region.\n"
    "NCDs (noncommunicable diseases) include "
    "cardiovascular diseases, cancer, diabetes, "
    "and chronic respiratory diseases."
)

fig.text(
    0.06, 0.895,
    subtitle,
    fontsize=11,
    color=secondary_color,
    ha="left",
    va="top",
    linespacing=1.6
)

# ==========================================
# 13. LEGEND
# ==========================================

legend_items = [
    Patch(
        facecolor=carolina_blue,
        label="Female (highlighted)"
    ),
    Patch(
        facecolor=navy,
        label="Male (highlighted)"
    ),
    Patch(
        facecolor=female_grey,
        label="Female (other regions)"
    ),
    Patch(
        facecolor=male_grey,
        label="Male (other regions)"
    )
]

fig.legend(
    handles=legend_items,
    loc="upper left",
    bbox_to_anchor=(0.29, 0.805),
    ncol=2,
    frameon=False,
    fontsize=10
)

# ==========================================
# 14. DATA SOURCE AND NOTES
# ==========================================

fig.text(
    0.06, 0.055,
    "Source: World Health Organization (WHO), "
    "Health Inequality Monitor / Global Health Observatory",
    fontsize=9,
    color=secondary_color
)

fig.text(
    0.06, 0.032,
    "Note: Probability of dying between ages "
    "30 and 70 from four major NCD categories. "
    "Bars represent unweighted country medians.",
    fontsize=9,
    color=secondary_color
)

fig.text(
    0.06, 0.012,
    "Regions are ordered by the average of their "
    "female and male country medians. "
    "Values are not population-weighted.",
    fontsize=9,
    color=secondary_color
)

# ==========================================
# 15. FINAL LAYOUT AND EXPORT
# ==========================================

fig.subplots_adjust(
    left=0.29,
    right=0.95,
    top=0.70,
    bottom=0.16
)

plt.savefig(
    "WHO_NCD_Mortality_Highlighted_UNC.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()
