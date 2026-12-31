import numpy as np

print("----------------------------------------")
print("     SCIENTIFIC DATA PROCESSING TOOL    ")
print("----------------------------------------")

n = int(input("\nHow many readings do you want to enter? "))
vals = []
for i in range(n):
    num = float(input(f"Enter reading {i + 1}: "))
    vals.append(num)

readings = np.array(vals)
baseline = np.zeros(n)

print("\n--- Array Details ---")
print("Original Readings :", readings)
print("Dimensions (ndim) :", readings.ndim)
print("Shape             :", readings.shape)
print("Total Items (size):", readings.size)
print("Data Type (dtype) :", readings.dtype)
print("Baseline (Zeros)  :", baseline)

print("\n--- Adjust Readings ---")
offset = float(input("Enter adjustment value to add (e.g., 2.5): "))
factor = float(input("Enter multiplier value to scale (e.g., 1.5): "))

print("\n--- Adjusted Arrays ---")
print(f"After adding {offset}     :", readings + offset)
print(f"After multiplying by {factor}:", readings * factor)
print("----------------------------------------")