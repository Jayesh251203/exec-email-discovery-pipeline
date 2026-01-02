import pandas as pd

IN_PATH = "data/processed/cleaned_base.csv"
OUT_PATH = "outputs/execs_shortlist.csv"

df = pd.read_csv(IN_PATH)

# Drop junk titles
df = df[~df["title"].isin(["–", "—", "(Title not stated)"])]

# Define senior keywords
senior_keywords = [
    "CMO",
    "Chief Marketing Officer",
    "CEO",
    "Founder",
    "COO",
    "CRO",
    "Chief Revenue Officer",
    "EVP",
    "SVP",
    "VP of Marketing",
    "Chief Product Officer",
    "CTO"
]

mask = df["title"].str.contains("|".join(senior_keywords), case=False, na=False)
df_senior = df[mask]

print("Senior exec candidates:", df_senior.shape[0])

df_senior.to_csv(OUT_PATH, index=False)
print(f"Saved shortlist to {OUT_PATH}")

