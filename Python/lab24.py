import csv

DEFAULT_CSV = "students_data.csv"

SAMPLE_ROWS = [
    ["Roll No", "Name", "Subject", "Marks"],
    ["101", "Aman", "Python", "85"],
    ["102", "Riya", "Python", "92"],
    ["103", "Rohan", "Python", "45"],
    ["104", "Neha", "Python", "78"],
    ["105", "Kabir", "Python", "39"],
    ["106", "Pooja", "Python", "63"],
]

def ensure_csv_exists(filename=DEFAULT_CSV):
    try:
        with open(filename, "r", newline="", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(SAMPLE_ROWS)

def read_all_students(filename=DEFAULT_CSV):
    ensure_csv_exists(filename)
    with open(filename, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    print("\n========================================")
    print("          ALL STUDENT RECORDS")
    print("========================================")
    print(f"{'Roll No':<10} {'Name':<15} {'Subject':<12} {'Marks':>6}")
    print("-" * 47)

    if not rows:
        print("No records found.")
        return

    for row in rows:
        print(
            f"{row.get('Roll No', '').strip():<10} "
            f"{row.get('Name', '').strip():<15} "
            f"{row.get('Subject', '').strip():<12} "
            f"{row.get('Marks', '').strip():>6}"
        )

    print("-" * 47)
    print(f"Total Records: {len(rows)}")

def filter_students_above_threshold(filename=DEFAULT_CSV, threshold=50):
    ensure_csv_exists(filename)
    qualified = []

    with open(filename, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                marks = int(row.get("Marks", "").strip())
            except (ValueError, AttributeError):
                continue
            if marks > threshold:
                qualified.append((row, marks))

    print(f"\n========================================")
    print(f"     STUDENTS WITH MARKS > {threshold}")
    print("========================================")
    print(f"{'Roll No':<10} {'Name':<15} {'Subject':<12} {'Marks':>6}")
    print("-" * 47)

    if not qualified:
        print("No students matched the threshold.")
    else:
        for row, marks in qualified:
            print(
                f"{row.get('Roll No', '').strip():<10} "
                f"{row.get('Name', '').strip():<15} "
                f"{row.get('Subject', '').strip():<12} "
                f"{marks:>6}"
            )

    print("-" * 47)
    print(f"Qualified Students Count: {len(qualified)}")

def print_menu():
    print("\n========================================")
    print("      STUDENT RESULT ANALYSIS SYSTEM")
    print("========================================")
    print("Select an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")

def main():
    ensure_csv_exists(DEFAULT_CSV)

    while True:
        print_menu()
        choice = input("\nEnter choice (1-3): ").strip()

        if choice == "1":
            read_all_students(DEFAULT_CSV)
        elif choice == "2":
            filter_students_above_threshold(DEFAULT_CSV, 50)
        elif choice == "3":
            print("Thank you for using Student Result Analysis System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()