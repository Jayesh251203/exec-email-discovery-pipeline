import pandas as pd

RAW_PATH = "data/raw/cmo_videos_names - cmo_videos_names.csv"
OUT_PATH = "data/processed/cleaned_base.csv"

df = pd.read_csv(RAW_PATH)

print("Initial shape:", df.shape)
print("Columns:", df.columns.tolist())

df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

df = df.rename(columns={
    "Name": "full_name",
    "Title": "title",
    "Company": "company",
    "Youtube URL": "youtube_url"
})

for col in ["full_name", "title", "company"]:
    df[col] = df[col].astype(str).str.strip()

df = df.dropna(subset=["full_name", "title", "company"])

df = df.drop_duplicates(subset=["full_name", "title", "company"])

print("After cleaning shape:", df.shape)

df.to_csv(OUT_PATH, index=False)
print(f"Saved cleaned data to {OUT_PATH}")
