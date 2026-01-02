import pandas as pd

INPUT_PATH = "outputs/after_validation.csv"
OUTPUT_PATH = "outputs/final_execs_for_email.csv"

def main():
    df = pd.read_csv(INPUT_PATH)

    df.columns = df.columns.str.strip().str.lower()

    # Keep only rows NOT marked as dropped
    df_final = df[df["verification status"] != "Dropped"]

    print(f"Rows before filtering: {df.shape[0]}")
    print(f"Rows after filtering: {df_final.shape[0]}")

    df_final.to_csv(OUTPUT_PATH, index=False)
    print(f"✅ Final exec list saved to {OUTPUT_PATH}")

if __name__ == "__main__":
    main()

