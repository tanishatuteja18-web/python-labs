import numpy as np

print("----------------------------------------")
print("      IMAGE DATA PROCESSING TOOL        ")
print("----------------------------------------")

# 1. Build the 4x4 grid
grid = np.arange(10, 170, 10).reshape(4, 4)

print("\n--- 1. Original 4x4 Pixel Grid ---")
print(grid)
print("Shape      :", grid.shape)
print("Dimensions :", grid.ndim)

# 2. Pixel indexing
print("\n--- 2. Pixel Indexing ---")
print("Top-left pixel   [0, 0]  :", grid[0, 0])
print("Bottom-right     [-1, -1]:", grid[-1, -1])

r = int(input("Enter row index (0-3) to inspect   : "))
c = int(input("Enter column index (0-3) to inspect: "))

if 0 <= r < 4 and 0 <= c < 4:
    print(f"Pixel at ({r}, {c}) = {grid[r, c]}")
else:
    print("Invalid index! Enter values between 0 and 3.")

# 3. Slicing & safe cropping
print("\n--- 3. Slicing & Cropping ---")
col_idx = int(input("Enter column index (0-3) to extract full column: "))
if 0 <= col_idx < 4:
    print(f"Column {col_idx} pixels:", grid[:, col_idx])
else:
    print("Invalid column index!")

crop = grid[:2, :2].copy()
print("\nCropped Top-Left 2x2 Region:")
print(crop)

add_val = int(input("Enter brightness value to add to cropped patch (e.g., 25): "))
bright_crop = crop + add_val
print("Brightened Crop:")
print(bright_crop)
print("Original Image Top-Left [0, 0] Still Unchanged:", grid[0, 0])

# 4. Reshape, transpose & flatten
print("\n--- 4. Reshaping & Orientation ---")
print("Reshaped (2x8):")
print(grid.reshape(2, 8))

print("Transposed (.T):")
print(grid.T)

flat = grid.flatten()
print("Flattened Back to 1D:", flat)
print("Flattened Shape     :", flat.shape)
print("----------------------------------------")