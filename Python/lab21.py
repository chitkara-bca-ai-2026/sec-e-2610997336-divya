DEFAULT_FILE = "document.txt"

SAMPLE_TEXT = (
    "Artificial intelligence is transforming modern industries.\n"
    "Python provides powerful libraries for text processing and data analysis.\n"
    "Defensive use file handling to avoid and resolve persistent errors.\n"
    "Modular programming ensures code is clear, reusable, and easy to maintain.\n"
)

def ensure_document_exists(filename=DEFAULT_FILE):
    try:
        with open(filename, "r", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(SAMPLE_TEXT)

def get_document_statistics(filename=DEFAULT_FILE):
    ensure_document_exists(filename)
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
    lines = content.splitlines()
    line_count = len(lines)
    word_count = len(content.split())
    char_count = len(content)
    return line_count, word_count, char_count

def display_document(filename=DEFAULT_FILE):
    ensure_document_exists(filename)
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
    print(f"\n--- Document Preview ({filename}) ---")
    for idx, line in enumerate(content.splitlines(), start=1):
        print(f"{idx} | {line}")

def print_menu():
    print("\n========================================")
    print("       DOCUMENT STATISTICS ANALYZER")
    print("========================================")
    print("Select an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")

def main():
    while True:
        print_menu()
        choice = input("\nEnter choice (1-3): ").strip()

        if choice == "1":
            line_count, word_count, char_count = get_document_statistics(DEFAULT_FILE)
            print("\n--- DOCUMENT REPORT ---")
            print(f"Target File     : {DEFAULT_FILE}")
            print(f"Total Lines     : {line_count}")
            print(f"Total Words     : {word_count}")
            print(f"Total Characters: {char_count}")
        elif choice == "2":
            display_document(DEFAULT_FILE)
        elif choice == "3":
            print("Thank you for using Document Statistics Analyzer. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()