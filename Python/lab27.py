import numpy as np

def read_values(n):
    values = []
    for i in range(1, n + 1):
        while True:
            try:
                val = float(input(f"Enter value {i}: ").strip())
                values.append(val)
                break
            except ValueError:
                print("Invalid input. Please enter a numeric value.")
    return np.array(values, dtype=float)

def main():
    print("\n========================================")
    print("     DATA ANALYSIS & VARIATION TOOL")
    print("========================================")

    while True:
        try:
            n = int(input("How many values do you want to analyze? ").strip())
            if n <= 0:
                print("Please enter a positive integer.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

    data = read_values(n)

    total_sum = np.sum(data)
    mean_val = np.average(data)
    min_val = np.min(data)
    max_val = np.max(data)
    variance_val = np.var(data)
    std_dev_val = np.std(data)

    above_mean = data[data > mean_val]

    print("\n--- Dataset Summary ---")
    print(f"Values Entered : {data}")
    print(f"Total Count    : {data.size}")
    print(f"Sum            : {total_sum:.2f}")
    print(f"Mean (Average) : {mean_val:.2f}")
    print(f"Minimum        : {min_val:.2f}")
    print(f"Maximum        : {max_val:.2f}")

    print("\n--- Spread & Variation Measures ---")
    print(f"Variance (var)        : {variance_val:.2f}")
    print(f"Std Deviation (std)   : {std_dev_val:.2f}")
    if std_dev_val < 10:
        print("Spread Insight        : Low variation (values stay close to the mean).")
    else:
        print("Spread Insight        : High variation (values are widely spread out).")

    print("\n--- Values Above Mean ---")
    print(f"Above-Mean Values     : {above_mean}")
    print(f"Count Above Mean      : {above_mean.size}")

if __name__ == "__main__":
    main()