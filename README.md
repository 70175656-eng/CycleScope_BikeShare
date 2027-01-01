# CycleScope — Bike Share Analytics Dashboard

An interactive data-visualization dashboard exploring hourly bicycle rental demand in Washington, D.C. The project combines a browser-based HTML/CSS/JavaScript dashboard with a reproducible Python exploratory data analysis (EDA) workflow.

> **Course alignment:** Python 3, Pandas, NumPy, Matplotlib, Seaborn and an HTML+JavaScript frontend. The browser dashboard is static and deployable on GitHub Pages; Python EDA is run locally and produces the ten required Matplotlib/Seaborn figures.

## Project objectives

- Load, inspect, clean and analyze an open real-world dataset.
- Explore hourly demand, seasonality, weather and time patterns.
- Present ten required chart types with clear labels and consistent styling.
- Provide six interactive filter dimensions; every filter updates all dashboard charts and KPI cards together.
- Document the dataset, workflow, limitations and reproducible setup.

## Dataset

**UCI Bike Sharing Dataset (hourly file `hour.csv`)** by Hadi Fanaee-T. It records hourly rental counts and related calendar, seasonal and weather information for Capital Bikeshare in Washington, D.C., during 2011–2012. UCI's repository metadata lists 17,389 instances and 13 features; the downloadable hourly CSV has 17,379 data rows plus its header and 17 columns and identifies the license as CC BY 4.0.

- Official dataset: https://archive.ics.uci.edu/dataset/275/bike-sharing-dataset
- DOI: https://doi.org/10.24432/C5W894
- License: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
- Detailed attribution and variable notes: [`data/DATA_SOURCE.md`](data/DATA_SOURCE.md)

### Download the original data

Keep the original downloaded filename `hour.csv` inside `data/`.

```bash
python data/download_dataset.py
```

The script downloads the official UCI archive and extracts the original `hour.csv`. If the script cannot access UCI from your network, download the archive manually from the official dataset page, extract `hour.csv`, and put it in `data/`.

## Repository structure

```text
BikeShare-Analytics-Dashboard/
├── index.html                  # Dashboard entry point (GitHub Pages)
├── assets/
│   ├── css/style.css           # Responsive visual design
│   └── js/
│       ├── dashboard.js        # Data loading, KPIs and app orchestration
│       ├── filters.js          # Shared, synchronized filter logic
│       └── charts.js           # Ten interactive Plotly visualizations
├── data/
│   ├── hour.csv                # Original UCI dataset (download separately)
│   ├── download_dataset.py     # Reproducible official download helper
│   └── DATA_SOURCE.md          # Dataset provenance and attribution
├── notebooks/analysis.ipynb    # Guided exploratory data analysis
├── analysis/eda.py             # Reproducible Python EDA and figures
├── analysis/requirements.txt   # Required Python packages
├── reports/figures/            # Ten generated Matplotlib/Seaborn charts
├── reports/eda_summary.json    # Generated descriptive summary
├── tests/                      # Data and filter checks
├── .github/workflows/pages.yml # GitHub Actions deployment
├── LICENSE                     # License for this project's code
└── README.md
```

## Python environment and EDA

Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python data/download_dataset.py
python analysis/eda.py
```

The EDA script reports raw and cleaned dimensions, missing values, duplicates, descriptive statistics, seasonal rental totals and correlations. It generates ten figures under `reports/figures/` using Matplotlib and Seaborn. The source dataset is not silently imputed; invalid dates, missing required fields, duplicate rows and invalid negative rental counts are handled explicitly. UCI reports no missing values in its source metadata, but the code still audits the actual downloaded file.

Open the notebook:

```bash
jupyter notebook notebooks/analysis.ipynb
```

## Dashboard: run locally

After downloading `data/hour.csv`, start a simple local server from the project root:

```bash
python -m http.server 8000
```

Open http://localhost:8000. The dashboard first looks for `data/hour.csv`; if it is absent, it attempts a public mirror of the UCI data. You can also use **Upload CSV instead** to load a local copy. A network connection is required for Plotly.js and Papa Parse CDNs.

## Dashboard features

### KPI cards

- Filtered record count
- Total rentals
- Average rentals per hour
- Highest hourly rental count and its timestamp

### Six synchronized filters

1. Search across row values.
2. Season dropdown.
3. Weather multi-select.
4. Numerical rental-count range.
5. Date range.
6. Working-day category.

The Reset all button restores the default filter state. Every filter updates all ten charts and KPI cards together.

### Ten required visualizations

| # | Chart | Dashboard question |
|---:|---|---|
| 1 | Pie chart | What share of rentals occurs in each season? |
| 2 | Histogram | How are hourly rental counts distributed? |
| 3 | Line chart | How does daily demand change over time? |
| 4 | Bar chart | Which hours have the highest average demand? |
| 5 | Scatter plot | How are temperature and demand associated? |
| 6 | Box plot | How does the rental distribution vary by season? |
| 7 | Heatmap | Which numeric features are correlated? |
| 8 | Area chart | How does cumulative rental volume build over time? |
| 9 | Count plot | How many hourly observations fall in each weather category? |
| 10 | Violin plot | How does the distribution/density of hourly rentals vary by season? |

The Python EDA script also produces all ten chart types with Matplotlib and Seaborn, satisfying the required visualization libraries. The browser dashboard uses Plotly.js for interactive rendering.

## GitHub Pages deployment

1. Create a public GitHub repository named `BikeShare-Analytics-Dashboard` (or another name you prefer).
2. Add the complete project folder and commit the files to the `main` branch.
3. Download `hour.csv` and add it under `data/hour.csv` before deployment if you want the dataset bundled with the repository. The source file is about 1.1 MB; verify current GitHub limits and repository policy before committing large data files.
4. Open **Settings → Pages** in the repository.
5. Set **Build and deployment → Source** to **GitHub Actions**.
6. Push to `main`. The workflow at `.github/workflows/pages.yml` publishes the root folder automatically.
7. Check **Actions** for a successful Pages deployment. The site URL is normally `https://YOUR-USERNAME.github.io/REPOSITORY-NAME/`.

Official guide: https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site

## Data dictionary (selected columns)

| Column | Meaning |
|---|---|
| `dteday` | Calendar date |
| `season` | 1 Spring, 2 Summer, 3 Fall, 4 Winter |
| `yr` | 0 = 2011, 1 = 2012 |
| `mnth`, `hr`, `weekday` | Month, hour and weekday indices |
| `holiday`, `workingday` | Holiday and working-day indicators |
| `weathersit` | Weather category (1–4) |
| `temp`, `atemp` | Normalized temperature and feeling temperature |
| `hum`, `windspeed` | Normalized humidity and wind speed |
| `casual`, `registered` | Hourly casual and registered rentals |
| `cnt` | Total hourly rentals (`casual + registered`) |

Temperature, feeling temperature, humidity and wind speed are normalized values in the original file; do not label them as raw physical units without converting them.

## Limitations and interpretation

- The data represents one bike-share system and two historical years; findings should not be generalized to all cities or current demand.
- Correlation does not establish causation.
- The browser's remote fallback is a convenience mirror. For reproducible submission, include the original UCI `hour.csv` in `data/` and cite UCI as the source.
- GitHub Pages hosts static files only; it does not execute Python. Python EDA therefore runs locally, while the HTML+JS dashboard is deployed on Pages.

## Academic reference

Fanaee-T, H. & Gama, J. (2013). Event labeling combining ensemble detectors and background knowledge. *Progress in Artificial Intelligence*. https://doi.org/10.1007/s13748-013-0040-3.

Dataset citation: Fanaee-T, H. (2013). *Bike Sharing* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5W894.
