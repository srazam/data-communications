import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data.csv")

# Only get data in 2021 and respective adult mortality rate indicator code
data_2021 = data[(data["date"] == 2021) & (data["indicator_abbr"] == "WHOSIS_000004")]

# Set up font size and type for plot
plt.rcParams.update({"font.family": "Times New Roman", "font.size": 10})

mort_rates = {}
region = ["African", "Americas", "Eastern Mediterranean", "European", "South-East Asia", "Western Pacific"]

# Get the mean of the female and male estimates across all countries for a region
for r in region:
    mort_rates.update({r : {}})
    regional = data_2021[data_2021["whoreg6"] == r]
    regional_f = regional[regional["subgroup"] == "Female"]["estimate"]
    regional_m = regional[regional["subgroup"] == "Male"]["estimate"]

    f_mean = regional_f.mean()
    m_mean = regional_m.mean()

    mort_rates[r]["Female"] = f_mean
    mort_rates[r]["Male"] = m_mean

fig, ax = plt.subplots()

# Get all of the mortality rates for each region between male and female
regions = list(mort_rates)
male_rates = [mort_rates[r]["Male"] for r in regions]
female_rates = [mort_rates[r]["Female"] for r in regions]

# Plot the chart
ax.bar(regions, male_rates, color="#13294B", label="Male")
ax.bar(regions, female_rates, bottom=male_rates, color="#4B9CD3", label="Female")
ax.set_title("Average Adult Mortality Rate (per 1000 People) in 2021 by Region")
ax.legend()
plt.xticks(rotation=0, ha="center")
fig.tight_layout()
plt.show()
