
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# ==========================================
# 1. FONT SETTINGS
# ==========================================

# Use Times New Roman if installed;
# otherwise use a similar serif font.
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
        "wbincome2025"
    ]
)

df["date"] = pd.to_numeric(
    df["date"], errors="coerce"
)

df["estimate"] = pd.to_numeric(
    df["estimate"], errors="coerce"
)

# ==========================================
# 3. FILTER HEALTHY LIFE EXPECTANCY
# ==========================================

hale = df[
    (df["indicator_abbr"] == "WHOSIS_000002") &
    (df["date"] == 2021) &
    (df["dimension"] == "Sex") &
    (df["subgroup"].isin(["Female", "Male"]))
].copy()

# Check for duplicate country-sex records
if hale.duplicated(["setting", "subgroup"]).any():
    raise ValueError(
        "Duplicate country-sex records found."
    )

# ==========================================
# 4. PREPARE COUNTRY-LEVEL DATA
# ==========================================

# Reshape so Female and Male become columns
hale_pivot = hale.pivot(
    index="setting",
    columns="subgroup",
    values="estimate"
).dropna(
    subset=["Female", "Male"]
).reset_index()

# Calculate unweighted female/male average
hale_pivot["birth_mean"] = (
    hale_pivot["Female"] +
    hale_pivot["Male"]
) / 2

# Get World Bank income classifications
income_info = (
    hale[["setting", "wbincome2025"]]
    .dropna()
    .drop_duplicates()
)

if income_info["setting"].duplicated().any():
    raise ValueError(
        "Conflicting country income classifications."
    )

# Merge country estimates with income categories
income_data = hale_pivot[
    ["setting", "birth_mean"]
].merge(
    income_info,
    on="setting",
    how="inner"
)

# ==========================================
# 5. DEFINE INCOME GROUPS
# ==========================================

income_order = [
    "Low-income",
    "Lower-middle-income",
    "Upper-middle-income",
    "High-income"
]

groups = [
    group for group in income_order
    if group in income_data["wbincome2025"].unique()
]

# ==========================================
# 6. UNC COLOR PALETTE
# ==========================================

dot_color = "#4B9CD3"       # Carolina Blue
median_color = "#13294B"    # Navy

text_color = "#262626"
secondary_color = "#666666"
grid_color = "#E5E5E5"

# ==========================================
# 7. CALCULATE FINDINGS
# ==========================================

group_medians = (
    income_data.groupby(
        "wbincome2025"
    )["birth_mean"]
    .median()
)

low = group_medians.get("Low-income", np.nan)
high = group_medians.get("High-income", np.nan)

if pd.notna(low) and pd.notna(high):
    gap = high - low

    subtitle = (
        f"In 2021, median healthy life expectancy was "
        f"{gap:.1f} years higher in high-income countries "
        f"({high:.1f} years)\n"
        f"than in low-income countries ({low:.1f} years), "
        f"highlighting substantial differences across "
        f"national income groups."
    )
else:
    subtitle = (
        "Healthy Life expectancy differs across national "
        "income categories, highlighting global health "
        "inequalities."
    )

# ==========================================
# 8. CREATE THE VISUALIZATION
# ==========================================

fig, ax = plt.subplots(
    figsize=(12, 6.5)
)

fig.patch.set_facecolor("white")
ax.set_facecolor("white")

# Reproducible jitter for country dots
rng = np.random.default_rng(42)

for i, group in enumerate(groups):

    values = income_data.loc[
        income_data["wbincome2025"] == group,
        "birth_mean"
    ]

    # Slightly spread dots vertically
    y = i + rng.uniform(
        -0.20, 0.20, len(values)
    )

    # Country dots (Carolina Blue)
    ax.scatter(
        values,
        y,
        s=42,
        color=dot_color,
        alpha=0.85,
        edgecolors="white",
        linewidth=0.4,
        zorder=2
    )

    median = values.median()

    # Median bar (Navy)
    ax.plot(
        [median, median],
        [i - 0.28, i + 0.28],
        color=median_color,
        linewidth=4,
        zorder=4
    )

    # Median number (Navy)
    ax.text(
        median + 0.7,
        i - 0.28,
        f"{median:.1f}",
        fontsize=11,
        fontweight="bold",
        color=median_color,
        ha="left"
    )

# ==========================================
# 9. AXES AND CHART DESIGN
# ==========================================

ax.set_yticks(range(len(groups)))

ax.set_yticklabels(
    groups,
    fontsize=11,
    color=text_color
)

ax.invert_yaxis()

ax.set_xlabel(
    "Healthy life expectancy at birth (years)",
    fontsize=11,
    labelpad=12,
    color=text_color
)

ax.set_ylabel("")

# Light gridlines
ax.grid(
    axis="x",
    color=grid_color,
    linewidth=0.8
)

ax.set_axisbelow(True)

# Remove unnecessary borders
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
# 10. TITLE AND SUBTITLE
# ==========================================

fig.text(
    0.06, 0.96,
    "How Does Healthy Life Expectancy Vary "
    "by National Income Level?",
    fontsize=18,
    fontweight="bold",
    color=text_color,
    ha="left",
    va="top"
)

fig.text(
    0.06, 0.88,
    subtitle,
    fontsize=11,
    color=secondary_color,
    ha="left",
    va="top",
    linespacing=1.5
)

# ==========================================
# 11. SOURCE AND METHODOLOGY
# ==========================================

fig.text(
    0.06, 0.045,
    "Source: WHO Global Health Observatory | "
    "2021 HALE estimates, 2025 World Bank "
    "income classifications",
    fontsize=9,
    color=secondary_color
)

fig.text(
    0.06, 0.022,
    "Note: Country values are unweighted female/male "
    "averages; each dot represents one country. "
    "Navy markers indicate group medians.",
    fontsize=9,
    color=secondary_color
)

# ==========================================
# 12. FINAL LAYOUT AND EXPORT
# ==========================================

fig.subplots_adjust(
    left=0.22,
    right=0.96,
    top=0.73,
    bottom=0.16
)

plt.savefig(
    "WHO_HALE_Income_Comparison_Times_New_Roman.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()
