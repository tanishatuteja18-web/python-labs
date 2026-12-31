import pandas as pd

print("----------------------------------------")
print("        STATISTICAL DATA ANALYSIS       ")
print("----------------------------------------")

df = pd.read_csv("campus_sales.csv")

print("\n--- Dataset ---")
print(df.to_string(index=False))

print("\n--- Numerical Column Statistics ---")
for col in ["Units_Sold", "Revenue"]:
    print(f"{col} -> Mean: {df[col].mean():.2f} | Max: {df[col].max()} | Min: {df[col].min()}")

col_choice = input("\nSelect column (Units_Sold / Revenue): ")

if col_choice in ["Units_Sold", "Revenue"]:
    print(f"\n--- Summary for '{col_choice}' ---")
    print(f"Mean Value    : {df[col_choice].mean():.2f}")
    print("Maximum Value :", df[col_choice].max())
    print("Minimum Value :", df[col_choice].min())

    print("\n--- Record with Highest Value ---")
    print(df.loc[df[col_choice].idxmax()])

    print("\n--- Record with Lowest Value ---")
    print(df.loc[df[col_choice].idxmin()])
else:
    print("Invalid column selected.")
print("----------------------------------------")