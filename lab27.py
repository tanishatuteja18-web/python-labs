import numpy as np

print("----------------------------------------")
print("      DATA ANALYSIS & VARIATION TOOL    ")
print("----------------------------------------")

n = int(input("\nHow many values do you want to analyze? "))
vals = []
for i in range(n):
    num = float(input(f"Enter value {i + 1}: "))
    vals.append(num)

data = np.array(vals)

total = np.sum(data)
mean = np.mean(data)
mn = np.min(data)
mx = np.max(data)
var = np.var(data)
std = np.std(data)

print("\n--- Dataset Summary ---")
print("Values Entered :", data)
print("Total Count    :", n)
print(f"Sum            : {total:.2f}")
print(f"Mean (Average) : {mean:.2f}")
print(f"Minimum        : {mn:.2f}")
print(f"Maximum        : {mx:.2f}")

print("\n--- Spread & Variation Measures ---")
print(f"Variance (var)      : {var:.2f}")
print(f"Std Deviation (std) : {std:.2f}")

if std < 10:
    print("Spread Insight      : Low variation (values stay close to the mean).")
else:
    print("Spread Insight      : High variation (values are widely spread out).")

above_mean = data[data > mean]
print("\n--- Values Above Mean ---")
print("Above-Mean Values :", above_mean)
print("Count Above Mean  :", len(above_mean))
print("----------------------------------------")