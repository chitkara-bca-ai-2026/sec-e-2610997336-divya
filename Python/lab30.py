import pandas as pd

DEFAULT_CSV = "campus_sales.csv"

SAMPLE_DATA = [
    ["Month", "City", "Units_Sold", "Revenue"],
    ["Jan", "Delhi", 120, 48000],
    ["Jan", "Pune", 95, 38000],
    ["Feb", "Delhi", 145, 58000],
    ["Feb", "Pune", 105, 42000],
    ["Mar", "Delhi", 110, 44000],
    ["Mar", "Pune", 115, 46000],
    ["Apr", "Delhi", 160, 64000],
    ["Apr", "Pune", 130, 52000],
]

def ensure_csv_exists(filename=DEFAULT_CSV):
    try:
        with open(filename, "r", encoding="utf-8"):
            pass
    except FileNotFoundError:
        df = pd.DataFrame(SAMPLE_DATA[1:], columns=SAMPLE_DATA[0])
        df.to_csv(filename, index=False)

def main():
    print("\n========================================")
    print("        STATISTICAL DATA ANALYSIS")
    print("========================================")

    ensure_csv_exists(DEFAULT_CSV)
    df = pd.read_csv(DEFAULT_CSV)

    print("\n--- Dataset ---")
    print(df.to_string(index=False))

    num_cols = ["Units_Sold", "Revenue"]
    print("\n--- Numerical Column Statistics ---")
    for col in num_cols:
        mean_val = df[col].mean()
        max_val = df[col].max()
        min_val = df[col].min()
        print(f"{col} -> Mean: {mean_val:.2f} | Max: {max_val} | Min: {min_val}")

    col = input("\nSelect column (Units_Sold / Revenue): ").strip()
    if col not in num_cols:
        print("Invalid column selected. Defaulting to 'Revenue'.")
        col = "Revenue"

    mean_val = df[col].mean()
    max_val = df[col].max()
    min_val = df[col].min()

    print(f"\n--- Summary for '{col}' ---")
    print(f"Mean Value   : {mean_val:.2f}")
    print(f"Maximum Value: {max_val}")
    print(f"Minimum Value: {min_val}")

    max_idx = df[col].idxmax()
    min_idx = df[col].idxmin()

    print("\n--- Record with Highest Value ---")
    print(df.loc[max_idx].to_string())

    print("\n--- Record with Lowest Value ---")
    print(df.loc[min_idx].to_string())

if __name__ == "__main__":
    main()