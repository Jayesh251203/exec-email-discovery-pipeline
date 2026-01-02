import pandas as pd

IN_PATH = "outputs/execs_shortlist.csv"
OUT_PATH = "outputs/execs_deduped.csv"

df = pd.read_csv(IN_PATH)

# Assign priority to titles 
def title_priority(title):
    title = title.lower()
    if "chief marketing officer" in title or title == "cmo":
        return 1
    if "evp" in title and "cmo" in title:
        return 2
    if "svp" in title and "cmo" in title:
        return 3
    if "vp of marketing" in title:
        return 4
    if "chief revenue officer" in title or "cro" in title:
        return 5
    if "ceo" in title:
        return 6
    return 10

df["priority"] = df["title"].apply(title_priority)

# Sort by priority
df = df.sort_values(by="priority")

# Deduplicate companies 
df = df.drop_duplicates(subset=["company"], keep="first")

print("After company dedupe:", df.shape[0])

df.to_csv(OUT_PATH, index=False)
print(f"Saved to {OUT_PATH}")

