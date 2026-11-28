## Closing the Survival Gap: Where Help Is Needed Most
This repository holds the data, code, and visualizations for our DATA 711 project on how life expectancy and mortality differ between countries, age groups, and sexes, to provide health resources where they are most needed. 
### Team : Sofia Azam, Swati Mishra Bhatnagar, Jackie Castro, Yanfei Liang

### 1. Project goals
- Showing the difference in life expectancy across countries with different income groups, age groups, and sexes.
- Present the findings clearly to non-technical decision makers like International NGOs.
- Help them provide the resources to those countries which are impacted the most.

### 2. Repo Contents
| Path | Type | Purpose |
|---|---|---|
| `data.csv` | Data | Project copy of the WHO dataset
| `LifeExpectancy-Birth-60.ipynb` | Notebook | Exploration and visualizations of life expectancy at birth and at age 60. |
| `life_expectancy.py` | Script | Life expectancy analysis and visuals. |
| `adult_mort_exp.py` | Script | Adult mortality rate visual (probability of dying between ages 15 and 60). |
| `mortality_rate_exp.py` | Script | Under-5 mortality rate visual. Commit: "Update under 5 mortality rate visual". |
| `premature_ncd.py` | Script | Premature noncommunicable disease (NCD) mortality visuals. |
| `income_status.py` | Script | Looks up World Bank income status for the regions analyzed. |
| `visualizations/` | Folder | Saved charts and figures produced by the scripts and notebook. |
| `documentation/` | Folder | Project related documentation- Project_Documentation.pdf, Project report - Report.pdf. |
| `requirements.txt` | Config | Python packages needed to run the code. |
| `.gitignore` | Config | Keeps local files (for example virtual environments and caches) out of version control. Confirm its contents. |
| `README.md` | Documentation | This file. We update it as the project changes. |

### 3. Data Variables
| Code | Indicator |
|---|---|
| `WHOSIS_000001` | Life expectancy at birth (years) |
| `WHOSIS_000015` | Life expectancy at age 60 (years) |
| `WHOSIS_000002` | Healthy life expectancy (HALE) at birth (years) |
| `WHOSIS_000007` | Healthy life expectancy (HALE) at age 60 (years) |
| `WHOSIS_000004` | Adult mortality rate (probability of dying between 15 and 60 years, per 1,000) |
| `NCDMORT3070` | Probability of dying between age 30 and 70 from cardiovascular disease, cancer, diabetes, or chronic respiratory disease (%) |
| `NCD_UNDER70` | Premature NCD deaths as a proportion of all NCD deaths (%) |
| `WHS2_131` | NCD mortality rate, age-standardized (per 100,000) |

### 4. Workflow steps

1. Written in the Project Documentation /documentation folder
2. Download the "Life expectancy and mortality" dataset from the WHO page.
   Save it as `data.csv`, and record the download date.
4. Set up the environment.
   ```bash
   git clone <repository-url>
   cd <repository-folder>
   python -m venv .venv
   # Windows: .venv\Scripts\activate    Mac/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```
5. Analyze and visualize - Run the scripts and notebook (see the table below). Charts go in `visualizations/`.
6. README: For reference and workflow

### 5. Dataset metadata

| Field | Value |
|---|---|
| **Dataset title** | Life expectancy and mortality (WHO Global Health Observatory) |
| **Collection** | WHO Health Inequality Data Repository |
| **Dataset ID** | `rep_gho_mortality` |
| **Publisher** | World Health Organization (WHO) |
| **Original source field** | WHO Global Health Observatory |
| **Dataset page** | https://www.who.int/data/sets/health-inequality-monitor-dataset#gho |
| **Methods documentation** | WHO life table methods, `ghe2019_life-table-methods.pdf` (linked from the WHO dataset page) |
| **How the data were collected** | National authorities in each country, together with the WHO Global Health Observatory. WHO publishes harmonized and modeled estimates and documents its methods. |
| **Time coverage** | 2000 to 2021 for most other indicators. |
| **Geographic coverage** | 196 countries and areas. 185 have the full 2000 to 2021 set of core indicators. |
| **Release / update date** | Updated in July 2026. 
| **Unit of observation** | One row = one country × one year × one indicator × one subgroup (for example Female or Male). |
| **Size** | 166,980 rows × 24 columns. |
| **Format** | CSV in this repository (`data.csv`). WHO's original download is an Excel file with two sheets: `data` and `About`. |
| **Contains personal data?** | No. All values are aggregated national statistics. |
| **License / terms of use** | Public for research use |

---
### 6. Dataset Variables/Indicators

| Code | Indicator |
|---|---|
| `WHOSIS_000001` | Life expectancy at birth (years) |
| `WHOSIS_000015` | Life expectancy at age 60 (years) |
| `WHOSIS_000002` | Healthy life expectancy (HALE) at birth (years) |
| `WHOSIS_000007` | Healthy life expectancy (HALE) at age 60 (years) |
| `WHOSIS_000004` | Adult mortality rate (probability of dying between 15 and 60 years, per 1,000) |
| `NCDMORT3070` | Probability of dying between age 30 and 70 from cardiovascular disease, cancer, diabetes, or chronic respiratory disease (%) |
| `NCD_UNDER70` | Premature NCD deaths as a proportion of all NCD deaths (%) |
| `WHS2_131` | NCD mortality rate, age-standardized (per 100,000) |

### 7. Access controls
- Repository visibility: Public
- Edit - Team members of this Group - Sofia Azam, Swati Mishra Bhatnagar, Jackie Castro, Yanfei Liang
