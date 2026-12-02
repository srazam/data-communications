import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

data = pd.read_csv("data.csv")

region = ["African", "Americas", "Eastern Mediterranean", "European", "South-East Asia", "Western Pacific"]
income_status = ["Low-income", "Lower-middle-income", "Upper-middle-income", "High-income"]
income_linewidth = {
    "Low-income": 4,
    "Lower-middle-income": 3,
    "Upper-middle-income": 2,
    "High-income": 1,
}

# Set colors for each region and font size/type
region_colors = {
    "African": "#4B9CD3",
    "Americas": "#13294B",
    "Eastern Mediterranean": "#2C5080",
    "European": "#B7D7ED",
    "South-East Asia": "#5B6670",
    "Western Pacific": "#A2AAAD",
}
plt.rcParams.update({"font.family": "Times New Roman", "font.size": 10})

# Get only data for the under-5 mortality rate and don't include records where date is null
under_five = data[
    (data["indicator_abbr"] == "MDG_0000000007")
    & data["subgroup"].isin(["Female", "Male"])
]
years = sorted(under_five["date"].dropna().unique())

fig, ax = plt.subplots()
highest_count = {}

# for each region, get the mean estimate value for the year and what the majority income status is
for region_name in region:
    highest_count.update({region_name : {}})
    regional = under_five[under_five["whoreg6"] == region_name]
    country_means = regional.groupby(["date", "iso3"])["estimate"].mean()
    means = country_means.groupby("date").mean().reindex(years)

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
        color=region_colors[region_name],
        linewidth=income_linewidth[highest_count[region_name]["status"]],
    )

# Plot chart, including thickness of chart based on income status
plt.title("Average Under-5 Mortality Rate (per 1000 Live Births) per Year")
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
    title="Majority income status",
    loc="right",
)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.show()

