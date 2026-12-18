import numpy as np

def read_index(prompt, min_val, max_val):
    while True:
        try:
            idx = int(input(prompt).strip())
            if min_val <= idx <= max_val:
                return idx
            print(f"Invalid index. Enter a value between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter an integer.")

def main():
    print("\n========================================")
    print("       IMAGE DATA PROCESSING TOOL")
    print("========================================")

    # 1. Build the 4x4 Pixel Grid (10, 20, ..., 160)
    grid = np.arange(10, 170, 10, dtype=int).reshape(4, 4)
    print("\n--- 1. Original 4x4 Pixel Grid ---")
    print(grid)
    print("Shape :", grid.shape)
    print("Dtype :", grid.dtype)

    # 2. Pixel Indexing & Column Slicing
    print("\n--- 2. Pixel Indexing ---")
    print("Top-left [0, 0]      :", grid[0, 0])
    print("Bottom-right [-1, -1]:", grid[-1, -1])

    row_idx = read_index("Enter row index (0-3) to inspect: ", 0, 3)
    col_idx = read_index("Enter column index (0-3) to inspect: ", 0, 3)
    print(f"Pixel at ({row_idx}, {col_idx}): {grid[row_idx, col_idx]}")

    print("\n--- 3. Slicing & Cropping ---")
    slice_col = read_index("Enter column index (0-3) to extract full column: ", 0, 3)
    print(f"Column {slice_col} pixels:", grid[:, slice_col])

    # 3. Safe Region Cropping (independent copy)
    cropped = grid[:2, :2].copy()
    print("\nCropped Top-Left 2x2 Region:")
    print(cropped)

    while True:
        try:
            delta = int(input("Enter brightness value to add to cropped patch: ").strip())
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")

    brightened = cropped + delta
    print("\nBrightened Crop:")
    print(brightened)
    print("Original Image Top-Left (0, 0) Still Unchanged:", grid[0, 0])

    # 4. Reshape, Transpose & Flatten
    print("\n--- 4. Reshaping & Orientation ---")
    reshaped = grid.reshape(2, 8)
    print("Reshaped (2x8):")
    print(reshaped)

    transposed = grid.T
    print("\nTransposed (.T):")
    print(transposed)

    flattened = grid.flatten()
    print("\nFlattened back to 1D:")
    print(flattened)
    print("Flattened Shape:", flattened.shape)

if __name__ == "__main__":
    main()
