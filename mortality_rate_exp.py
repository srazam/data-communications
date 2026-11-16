import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotx
from matplotlib.lines import Line2D

data = pd.read_csv("data.csv")

# under_five_mort_f = data_f[data_f["indicator_abbr"] == "MDG_0000000007"]
# inft_mort_f = data_f[data_f["indicator_abbr"] == "MDG_0000000001"]

# under_five_mort_m = data_m[data_m["indicator_abbr"] == "MDG_0000000007"]
# inft_mort_m = data_m[data_m["indicator_abbr"] == "MDG_0000000001"]

# adult_mortality_f = data_f[(data_f["indicator_abbr"] == "WHOSIS_000004")]
# adult_mortality_m = data_m[(data_m["indicator_abbr"] == "WHOSIS_000004")]

region = ["African", "Americas", "Eastern Mediterranean", "European", "South-East Asia", "Western Pacific"]
income_status = ["Low-income", "Lower-middle-income", "Upper-middle-income", "High-income"]
income_linewidth = {
    "Low-income": 4,
    "Lower-middle-income": 3,
    "Upper-middle-income": 2,
    "High-income": 1,
}

under_five = data[
    (data["indicator_abbr"] == "MDG_0000000007")
    & data["subgroup"].isin(["Female", "Male"])
]
years = sorted(under_five["date"].dropna().unique())

fig, ax = plt.subplots()
highest_count = {}

for region_name in region:
    highest_count.update({region_name : {}})
    regional = under_five[under_five["whoreg6"] == region_name]
    means = regional.groupby("date")["estimate"].mean().reindex(years)

    for i in income_status:
        count = regional['wbincome2025'].value_counts().get(i, 0)
        if i == "Low-income":
            highest_count[region_name]['status'] = "Low-income"
            highest_count[region_name]['count'] = count

        if count > highest_count[region_name]['count']:
            highest_count[region_name]['status'] = i
            highest_count[region_name]['count'] = count

    ax.plot(
        years,
        means,
        label=region_name,
        linewidth=income_linewidth[highest_count[region_name]["status"]],
    )

plt.title("Average Under-5 Mortality Rate (per 1000 People) per Year")
region_handles = [
    Line2D([0], [0], color=line.get_color(), linewidth=2, label=line.get_label())
    for line in ax.lines
]
region_legend = ax.legend(
    handles=region_handles,
    title="Region",
    loc="upper right",
)
ax.add_artist(region_legend)

income_handles = [
    Line2D(
        [0],
        [0],
        color="black",
        linewidth=income_linewidth[status],
        label=status,
    )
    for status in income_status
]
ax.legend(
    handles=income_handles,
    title="Majority income status\n(line thickness)",
    loc="right",
)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.show()

