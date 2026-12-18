import numpy as np

def read_readings(n):
    values = []
    for i in range(1, n + 1):
        while True:
            try:
                val = float(input(f"Enter reading {i}: ").strip())
                values.append(val)
                break
            except ValueError:
                print("Invalid input. Please enter a decimal number.")
    return np.array(values, dtype=float)

def display_array_details(readings, baseline):
    print("\n--- Array Details ---")
    print("Original Readings :", readings)
    print("Dimensions (ndim) :", readings.ndim)
    print("Shape             :", readings.shape)
    print("Total Items (size):", readings.size)
    print("Data Type (dtype) :", readings.dtype)
    print("Baseline (Zeros)  :", baseline)

def main():
    print("\n========================================")
    print("     SCIENTIFIC DATA PROCESSING TOOL")
    print("========================================")

    while True:
        try:
            n = int(input("How many readings do you want to enter? ").strip())
            if n <= 0:
                print("Please enter a positive integer.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

    readings = read_readings(n)
    baseline = np.zeros(n, dtype=float)

    display_array_details(readings, baseline)

    print("\n--- Adjust Readings ---")
    while True:
        try:
            offset = float(input("Enter adjustment value to add (e.g., 2.5): ").strip())
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    while True:
        try:
            factor = float(input("Enter multiplier value to scale (e.g., 1.5): ").strip())
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    added = readings + offset
    scaled = readings * factor

    print("\n--- Adjusted Arrays ---")
    print(f"After adding {offset}       :", added)
    print(f"After multiplying by {factor}:", scaled)

if __name__ == "__main__":
    main()