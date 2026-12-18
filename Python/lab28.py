import pandas as pd

def main():
    print("\n========================================")
    print("  EMPLOYEE RECORD MANAGEMENT SYSTEM")
    print("========================================")

    # 1. Create the Employee DataFrame (5 records)
    data = {
        "Emp_ID": [101, 102, 103, 104, 105],
        "Name": ["Aman", "Riya", "Karan", "Neha", "Vikram"],
        "Department": ["IT", "HR", "IT", "Finance", "HR"],
        "Salary": [55000, 48000, 62000, 60000, 46000],
    }
    df = pd.DataFrame(data)

    print("\n--- 1. Employee Table ---")
    print(df.to_string(index=False))

    # 2. Inspect Basic Table Details
    print("\n--- 2. Basic DataFrame Information ---")
    print(f"Shape (Rows, Columns): {df.shape}")
    print(f"Column Names         : {list(df.columns)}")
    print("\nFirst 3 Rows:")
    print(df.head(3).to_string(index=False))

    # 3. Salary Summary & Bonus Column
    avg_salary = df["Salary"].mean()
    max_salary = df["Salary"].max()
    min_salary = df["Salary"].min()

    print("\n--- 3. Salary Summary & Bonus Column ---")
    print(f"Average Salary: {avg_salary:.2f}")
    print(f"Highest Salary: {max_salary}")
    print(f"Lowest Salary : {min_salary}")

    df["Bonus"] = df["Salary"] * 0.10
    print("\nUpdated Table with 10% Bonus:")
    print(df.to_string(index=False))

    # Filter by Department
    dept = input("\nEnter Department to search (IT / HR / Finance): ").strip()
    filtered = df[df["Department"] == dept]

    print(f"\n--- Employees in '{dept}' Department ---")
    if filtered.empty:
        print("No matching employee records found.")
    else:
        print(filtered.to_string(index=False))

if __name__ == "__main__":
    main()