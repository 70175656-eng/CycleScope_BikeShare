"""Reproducible exploratory data analysis for the UCI Bike Sharing dataset.
Run from the repository root: python analysis/eda.py
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "hour.csv"
OUT = ROOT / "reports" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
SEASON = {1: "Spring", 2: "Summer", 3: "Fall", 4: "Winter"}
WEATHER = {1: "Clear / Partly cloudy", 2: "Mist / Cloudy", 3: "Light rain / Snow", 4: "Heavy rain / Snow"}


def load_and_clean(path=DATA):
    if not Path(path).exists():
        raise FileNotFoundError(f"{path} not found. Run: python data/download_dataset.py")
    raw = pd.read_csv(path)
    expected = {"dteday", "season", "hr", "weathersit", "temp", "hum", "windspeed", "casual", "registered", "cnt"}
    missing = expected - set(raw.columns)
    if missing:
        raise ValueError(f"Dataset is missing expected columns: {sorted(missing)}")
    report = {"raw_rows": int(len(raw)), "raw_columns": int(raw.shape[1]), "missing_values": raw.isna().sum().to_dict(), "duplicate_rows": int(raw.duplicated().sum())}
    df = raw.drop_duplicates().copy()
    df["dteday"] = pd.to_datetime(df["dteday"], errors="coerce")
    numeric = [c for c in df.columns if c not in {"dteday"}]
    for col in numeric:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["dteday", "cnt", "season", "hr"]).copy()
    df = df[df["cnt"] >= 0]
    df["season_name"] = df["season"].map(SEASON)
    df["weather_name"] = df["weathersit"].map(WEATHER)
    df["date"] = df["dteday"].dt.date
    df["year"] = df["dteday"].dt.year
    report.update({"clean_rows": int(len(df)), "clean_columns": int(df.shape[1]), "rows_removed": int(len(raw)-len(df)), "clean_missing_values": df.isna().sum().to_dict()})
    return raw, df, report


def save_figures(df):
    sns.set_theme(style="whitegrid", context="notebook", palette="Set2")
    plt.rcParams.update({"figure.facecolor":"white", "axes.facecolor":"#fbfcfe", "axes.titleweight":"bold"})
    figures = []
    def save(name):
        plt.tight_layout(); plt.savefig(OUT/name, dpi=170, bbox_inches="tight"); plt.close(); figures.append(name)
    # 1 Pie
    s = df.groupby("season_name")["cnt"].sum().reindex(["Spring","Summer","Fall","Winter"], fill_value=0).fillna(0)
    plt.figure(figsize=(7,5)); plt.pie(s.values, labels=s.index, autopct="%1.1f%%", startangle=90, wedgeprops={"width":.42,"edgecolor":"white"}); plt.title("Share of Rentals by Season"); save("01_season_pie.png")
    # 2 Histogram
    plt.figure(figsize=(8,5)); sns.histplot(data=df, x="cnt", bins=35, kde=True, color="#4f9d91"); plt.title("Distribution of Hourly Bike Rentals"); plt.xlabel("Rentals per hour"); save("02_rental_histogram.png")
    # 3 Line
    daily=df.groupby("dteday",as_index=False)["cnt"].sum(); plt.figure(figsize=(11,5)); sns.lineplot(data=daily,x="dteday",y="cnt",color="#277da1",linewidth=1.4); plt.title("Daily Bike Rental Trend"); plt.xlabel("Date"); plt.ylabel("Daily rentals"); save("03_daily_line.png")
    # 4 Bar
    hourly=df.groupby("hr",as_index=False)["cnt"].mean(); plt.figure(figsize=(9,5)); sns.barplot(data=hourly,x="hr",y="cnt",color="#70b7a8"); plt.title("Average Rentals by Hour of Day"); plt.xlabel("Hour (24-hour clock)"); plt.ylabel("Average rentals per hour"); save("04_hourly_bar.png")
    # 5 Scatter
    plt.figure(figsize=(8,5)); sns.scatterplot(data=df.sample(min(4000,len(df)),random_state=42),x="temp",y="cnt",hue="season_name",alpha=.55,s=22); plt.title("Temperature and Hourly Rental Demand"); plt.xlabel("Normalized temperature"); plt.ylabel("Rentals per hour"); plt.legend(title="Season"); save("05_temperature_scatter.png")
    # 6 Box
    plt.figure(figsize=(8,5)); sns.boxplot(data=df,x="season_name",y="cnt",order=["Spring","Summer","Fall","Winter"],showfliers=False); plt.title("Rental Distribution by Season"); plt.xlabel("Season"); plt.ylabel("Rentals per hour"); save("06_season_box.png")
    # 7 Heatmap
    numeric=df.select_dtypes(include=np.number).drop(columns=["instant"],errors="ignore"); corr=numeric.corr(); plt.figure(figsize=(11,8)); sns.heatmap(corr,cmap="vlag",center=0,annot=True,fmt=".2f",square=False,linewidths=.4); plt.title("Correlation Matrix of Numeric Features"); save("07_correlation_heatmap.png")
    # 8 Area
    daily=df.groupby("dteday")["cnt"].sum().sort_index(); plt.figure(figsize=(11,5)); plt.fill_between(daily.index,daily.values,color="#e69f9a",alpha=.45); plt.plot(daily.index,daily.values,color="#c56b76",linewidth=1); plt.title("Daily Rental Volume (Area Chart)"); plt.xlabel("Date"); plt.ylabel("Daily rentals"); save("08_daily_area.png")
    # 9 Count
    plt.figure(figsize=(8,5)); sns.countplot(data=df,x="weather_name",order=[WEATHER[i] for i in sorted(WEATHER) if i in df.weathersit.unique()],color="#4f9d91"); plt.title("Number of Hourly Records by Weather Category"); plt.xlabel("Weather category"); plt.ylabel("Number of observations"); plt.xticks(rotation=15,ha="right"); save("09_weather_count.png")
    # 10 Violin
    plt.figure(figsize=(8,5)); sns.violinplot(data=df,x="season_name",y="cnt",order=["Spring","Summer","Fall","Winter"],inner="quartile",cut=0); plt.title("Density of Hourly Rentals by Season"); plt.xlabel("Season"); plt.ylabel("Rentals per hour"); save("10_season_violin.png")
    return figures


def main():
    raw, df, report = load_and_clean()
    report["descriptive_statistics"] = df[["temp","atemp","hum","windspeed","casual","registered","cnt"]].describe().round(3).to_dict()
    report["season_rentals"] = df.groupby("season_name")["cnt"].sum().sort_values(ascending=False).to_dict()
    report["hourly_average"] = df.groupby("hr")["cnt"].mean().round(2).to_dict()
    report["correlation_with_total_rentals"] = df.select_dtypes(include=np.number).corr()["cnt"].sort_values(ascending=False).round(3).to_dict()
    figures=save_figures(df); report["figures"] = figures
    (ROOT/"reports"/"eda_summary.json").write_text(json.dumps(report,indent=2,default=str),encoding="utf-8")
    print(f"Raw data: {report['raw_rows']:,} rows × {report['raw_columns']} columns")
    print(f"Clean data: {report['clean_rows']:,} rows; removed {report['rows_removed']:,} invalid/duplicate rows")
    print("Season totals:", report["season_rentals"])
    print("Correlation with cnt:", report["correlation_with_total_rentals"])
    print(f"Saved {len(figures)} figures to {OUT}")

if __name__ == "__main__": main()
