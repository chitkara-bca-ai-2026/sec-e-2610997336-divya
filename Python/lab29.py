import pandas as pd

DEFAULT_CSV = "sales_data.csv"

SAMPLE_DATA = [
    ["Txn_ID", "Customer", "City", "Category", "Amount"],
    ["T101", "Aman", "Delhi", "Electronics", 3100],
    ["T102", "Riya", "Pune", "Stationery", 450],
    ["T103", "Karan", "Delhi", "Furniture", 4500],
    ["T104", "Neha", "Chandigarh", "Electronics", 5200],
    ["T105", "Vikram", "Pune", "Electronics", 2100],
    ["T106", "Simran", "Delhi", "Stationery", 750],
    ["T107", "Kabir", "Chandigarh", "Furniture", 3800],
    ["T108", "Ananya", "Pune", "Stationery", 1200],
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
    print("           SALES DATA ANALYSIS")
    print("========================================")

    ensure_csv_exists(DEFAULT_CSV)
    df = pd.read_csv(DEFAULT_CSV)

    print("\n--- 1. All Sales Transactions ---")
    print(df.to_string(index=False))
    print(f"\nDataset Shape: {df.shape}")
    print("First 5 Rows:")
    print(df.head(5).to_string(index=False))

    while True:
        try:
            min_amt = float(input("\nEnter minimum amount to filter: ").strip())
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    filtered_amt = df[df["Amount"] >= min_amt]
    print(f"\n--- 2. Transactions with Amount >= {min_amt:.2f} ---")
    if filtered_amt.empty:
        print("No matching transactions found.")
    else:
        print(filtered_amt.to_string(index=False))
    print(f"Total Matching Records: {len(filtered_amt)}")

    city = input("\nEnter City name to filter: ").strip()
    filtered_city_amt = df[(df["City"] == city) & (df["Amount"] >= min_amt)]

    print(f"\n--- 3. Transactions in '{city}' with Amount >= {min_amt:.2f} ---")
    if filtered_city_amt.empty:
        print("No matching transactions found.")
    else:
        print(filtered_city_amt.to_string(index=False))
    print(f"Total Matching Records: {len(filtered_city_amt)}")

if __name__ == "__main__":
    main()