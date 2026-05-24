import pandas as pd

print("Reading saved FBref page...")

tables = pd.read_html("fbref_page.html")

# Find the player stats table
for i, table in enumerate(tables):
    if "Player" in str(table.columns) and "Gls" in str(table.columns):
        df = table
        print(f"Found table {i} with {len(df)} rows")
        break

df.columns = [col[1] if isinstance(col, tuple) else col for col in df.columns]
df = df[df["Player"] != "Player"]
df = df.dropna(subset=["Player"])
df.to_csv("fbref_PL_2025-26.csv", index=False)
print(f"Done! Saved {len(df)} players")
print(df.columns.tolist())
print(df.head(5))