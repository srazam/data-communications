import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge

region = ["African", "Americas", "Eastern Mediterranean", "European", "South-East Asia", "Western Pacific"]
income_status = ["Low-income", "Lower-middle-income", "Upper-middle-income", "High-income"]
data = pd.read_csv("data.csv")
countries = data.drop_duplicates(subset="iso3", keep="first")

highest_count = {}
low_income_percentages = {}

plt.rcParams.update({"font.family": "Times New Roman", "font.size": 10})

for region_name in region:
    highest_count.update({region_name : {}})
    total_countries = 0
    regional = countries[(countries["whoreg6"] == region_name)]

    for i in income_status:
        count = regional['wbincome2025'].value_counts().get(i, 0)
        highest_count[region_name][i] = count
        total_countries += count

    low_income_percentages[region_name] = (
        highest_count[region_name]["Low-income"] / total_countries * 100
        if total_countries
        else 0
    )

fig, axes = plt.subplots(2, 3, figsize=(12, 7))
axes = axes.flatten()

for ax, region_name in zip(axes, region):
    percentage = low_income_percentages[region_name]

    ax.add_patch(
        Wedge(
            (0.5, 0.5),
            0.4,
            theta1=0,
            theta2=180,
            width=0.12,
            facecolor="#E5E7EB",
            edgecolor="none",
        )
    )
    ax.add_patch(
        Wedge(
            (0.5, 0.5),
            0.4,
            theta1=0,
            theta2=180 * percentage / 100,
            width=0.12,
            facecolor="#4B9CD3",
            edgecolor="none",
        )
    )

    ax.text(
        0.5,
        0.57,
        f"{percentage:.1f}%",
        ha="center",
        va="center",
        fontsize=18,
        fontweight="bold",
    )
    ax.set_title(region_name, fontsize=11, pad=2)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

fig.suptitle("Percent of Countries with Low-Income Status by Region", fontsize=16)

fig.text(
    0.5,
    0.925,
    "Countries are counted once using their first ISO3 occurrence in the dataset",
    ha="center",
    fontsize=10,
)

fig.tight_layout(rect=[0, 0, 1, 0.90])
plt.show()

fig.tight_layout()
plt.show()