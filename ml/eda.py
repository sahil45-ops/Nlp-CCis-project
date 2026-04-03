import pandas as pd

# correct file path
file_path = "ml/data/complaints_part19.csv"

# load Excel file
df = pd.read_csv(file_path)

print("Step 1: Loaded dataset")

# total rows
total_rows = len(df)
print("Total rows:", total_rows)

# column names
print("\nColumns:")
print(df.columns)

# filter rows with text
df_clean = df[df["Consumer complaint narrative"].notna()]
df_clean = df_clean[df_clean["Consumer complaint narrative"].astype(str).str.strip() != ""]

clean_rows = len(df_clean)

# percentage
percentage = (clean_rows / total_rows) * 100

print("\nRows with text:", clean_rows)
print("Usable %:", percentage)

# sample output
print("\nSample data:")
print(df_clean[["Consumer complaint narrative", "Issue"]].head(5))