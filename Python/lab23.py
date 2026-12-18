DEFAULT_FILE = "student_marks.txt"

SAMPLE_RECORDS = (
    "Aman,85\n"
    "Riya,92\n"
    "Karan,78\n"
)

def ensure_file_exists(filename=DEFAULT_FILE):
    try:
        with open(filename, "r", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(SAMPLE_RECORDS)

def save_student(filename, name, marks):
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"{name},{marks}\n")
    print(f"Saved record: {name} ({marks})")

def display_and_calculate_average(filename=DEFAULT_FILE):
    ensure_file_exists(filename)
    records = []

    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            clean = line.strip()
            if not clean:
                continue
            parts = clean.split(",")
            if len(parts) != 2:
                continue
            name = parts[0].strip()
            try:
                marks = int(parts[1].strip())
            except ValueError:
                continue
            records.append((name, marks))

    print("\n========================================")
    print("         STUDENT MARKS RECORDS")
    print("========================================")
    print(f"{'No.':<5} {'Student Name':<20} {'Marks Obtained':>14}")
    print("-" * 41)

    if not records:
        print("No valid student records found.")
        return

    for idx, (name, marks) in enumerate(records, start=1):
        print(f"{idx:<5} {name:<20} {marks:>14}")

    total_marks = sum(marks for _, marks in records)
    average = total_marks / len(records)

    print("-" * 41)
    print(f"Total Students : {len(records)}")
    print(f"Total Marks    : {total_marks}")
    print(f"Class Average  : {average:.2f}")

def print_menu():
    print("\n========================================")
    print("       STUDENT MARKS FILE HANDLING TOOL")
    print("========================================")
    print("Select an operation:")
    print("1. Add & Store Student Marks")
    print("2. Display Records & Class Average")
    print("3. Exit")

def main():
    ensure_file_exists(DEFAULT_FILE)

    while True:
        print_menu()
        choice = input("\nEnter choice (1-3): ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip()
            if not name:
                print("Error: Student name cannot be empty.")
                continue
            try:
                marks = int(input("Enter marks (0-100): ").strip())
                if marks < 0 or marks > 100:
                    print("Error: Marks must be between 0 and 100.")
                    continue
            except ValueError:
                print("Error: Please enter a valid integer for marks.")
                continue
            save_student(DEFAULT_FILE, name, marks)
        elif choice == "2":
            display_and_calculate_average(DEFAULT_FILE)
        elif choice == "3":
            print("Thank you for using Student Marks Tool. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()