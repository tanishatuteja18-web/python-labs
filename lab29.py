import pandas as pd

print("----------------------------------------")
print("           SALES DATA ANALYSIS          ")
print("----------------------------------------")

df = pd.read_csv("sales_data.csv")

print("\n--- 1. All Sales Transactions ---")
print(df.to_string(index=False))

print("\nDataset Shape:", df.shape)
print("First 5 Rows :")
print(df.head().to_string(index=False))

min_amt = float(input("\nEnter minimum amount to filter: "))
amt_filtered = df[df["Amount"] > min_amt]

print(f"\n--- 2. Transactions with Amount > {min_amt:.2f} ---")
print(amt_filtered.to_string(index=False))
print("Total Matching Records:", len(amt_filtered))

city = input("\nEnter City name to filter: ")
both_filtered = df[(df["City"] == city) & (df["Amount"] > min_amt)]

print(f"\n--- 3. Transactions in '{city}' with Amount > {min_amt:.2f} ---")
print(both_filtered.to_string(index=False))
print("Total Matching Records:", len(both_filtered))
print("----------------------------------------")