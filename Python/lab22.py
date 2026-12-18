DEFAULT_FILE = "report.txt"

SAMPLE_REPORT = (
    "Annual Technology and AI Progress Report.\n"
    "The adoption of Artificial Intelligence accelerated across business units.\n"
    "AI algorithms improved diagnostic accuracy in healthcare operations.\n"
    "Data engineering pipelines were upgraded to support real-time data streaming.\n"
    "The company plans further investments in AI research and machine learning.\n"
)

def ensure_report_exists(filename=DEFAULT_FILE):
    try:
        with open(filename, "r", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(SAMPLE_REPORT)

def search_keyword(filename, keyword):
    ensure_report_exists(filename)
    key_lower = keyword.lower()
    total_occurrences = 0
    matched_lines = []

    with open(filename, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, start=1):
            clean_line = line.rstrip("\r\n")
            count = clean_line.lower().count(key_lower)
            if count > 0:
                total_occurrences += count
                matched_lines.append((line_num, count, clean_line))

    print(f"\n--- Search Results for '{keyword}' ---")
    if not matched_lines:
        print("No matches found.")
    else:
        for line_num, count, text in matched_lines:
            label = "match" if count == 1 else "matches"
            print(f"Line {line_num} ({count} {label}): {text}")

    print(f"\nTotal occurrences of '{keyword}': {total_occurrences}")
    return total_occurrences

def display_document(filename=DEFAULT_FILE):
    ensure_report_exists(filename)
    print(f"\n--- Full Report Document ({filename}) ---")
    with open(filename, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, start=1):
            print(f"{line_num} | {line.rstrip(chr(10) + chr(13))}")

def print_menu():
    print("\n========================================")
    print("         KEYWORD SEARCH UTILITY")
    print("========================================")
    print("Select an operation:")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")

def main():
    while True:
        print_menu()
        choice = input("\nEnter choice (1-3): ").strip()

        if choice == "1":
            keyword = input("Enter keyword to search: ").strip()
            if not keyword:
                print("Please enter a non-empty keyword.")
                continue
            search_keyword(DEFAULT_FILE, keyword)
        elif choice == "2":
            display_document(DEFAULT_FILE)
        elif choice == "3":
            print("Thank you for using Keyword Search Utility. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()