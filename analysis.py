"""
Netflix Movies and TV Shows - Exploratory Data Analysis
Run from the project root: python analysis.py
Dataset note: included CSV is a synthetic practice sample. Replace it with the
official Kaggle Netflix titles CSV to analyze the real catalog.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "netflix_titles_sample.csv"
OUT = ROOT / "visualizations"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
print("Rows and columns:", df.shape)
print("\nMissing values:\n", df.isna().sum())
print("\nDuplicate rows:", df.duplicated().sum())

df = df.drop_duplicates().copy()
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
df["year_added"] = df["date_added"].dt.year
df["duration_value"] = pd.to_numeric(df["duration"].astype(str).str.extract(r"(\\d+)")[0], errors="coerce")

# Export cleaned data
df.to_csv(ROOT / "data" / "netflix_titles_cleaned_sample.csv", index=False)

def save_bar(series, title, xlabel, filename, horizontal=False):
    plt.figure(figsize=(8, 4))
    if horizontal:
        series.sort_values().plot(kind="barh")
    else:
        series.plot(kind="bar")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Number of titles")
    plt.tight_layout()
    plt.savefig(OUT / filename, dpi=150)
    plt.close()

save_bar(df["type"].value_counts(), "Movies vs TV Shows (sample)", "Content type", "01_content_type.png")
save_bar(df["release_year"].value_counts().sort_index(), "Titles by release year (sample)", "Release year", "02_release_year.png")
save_bar(df["country"].value_counts().head(10), "Top countries (sample)", "Country", "03_top_countries.png", True)
save_bar(df["listed_in"].value_counts().head(10), "Most common categories (sample)", "Titles", "04_categories.png", True)
save_bar(df["rating"].value_counts(), "Content ratings (sample)", "Rating", "05_ratings.png")

print("\nContent type counts:\n", df["type"].value_counts())
print("\nTop countries:\n", df["country"].value_counts().head(5))
print("\nTop categories:\n", df["listed_in"].value_counts().head(5))
print("\nAnalysis complete. Charts saved in visualizations/.")
