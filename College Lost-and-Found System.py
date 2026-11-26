"""
College Lost-and-Found System
-----------------------------
A menu-driven Python application that lets students report lost items,
register found items, search, update status and delete records.
Storage: JSON file (lost_found_data.json) in the same folder.
"""

import json
from datetime import date

DATA_FILE = "lost_found_data.json"
CATEGORIES = ["ID Card", "Books", "Wallet", "Mobile Phone", "Keys",
              "Water Bottle", "Other"]
STATUSES = ["Lost", "Found", "Returned"]


# ---------------------------- File handling ---------------------------- #
def load_items():
    """Read all records from the JSON file; return an empty list if none."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Warning: data file is corrupted. Starting with an empty list.")
        return []


def save_items(items):
    """Write all records to the JSON file."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(items, f, indent=4)
    except OSError as err:
        print(f"Error: could not save data ({err}).")


# ---------------------------- Input helpers ---------------------------- #
def read_text(prompt):
    """Keep asking until the user enters a non-empty string."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  This field cannot be empty. Please try again.")


def read_choice(title, options):
    """Show a numbered list and return the option the user picks."""
    print(f"\n{title}")
    for i, opt in enumerate(options, start=1):
        print(f"  {i}. {opt}")
    while True:
        try:
            n = int(input("Enter choice number: "))
            if 1 <= n <= len(options):
                return options[n - 1]
        except ValueError:
            pass
        print(f"  Invalid input. Enter a number between 1 and {len(options)}.")


def read_id(prompt="Enter item ID: "):
    """Read a numeric item ID; return None if input is not a number."""
    try:
        return int(input(prompt))
    except ValueError:
        print("  Item ID must be a number.")
        return None


def find_by_id(items, item_id):
    for item in items:
        if item["id"] == item_id:
            return item
    return None


# ------------------------------ Features ------------------------------- #
def add_item(items, status):
    """Add a lost report (status='Lost') or a found item (status='Found')."""
    label = "LOST ITEM REPORT" if status == "Lost" else "FOUND ITEM REGISTRATION"
    print(f"\n--- {label} ---")
    new_id = max((i["id"] for i in items), default=0) + 1
    record = {
        "id": new_id,
        "name": read_text("Item name: "),
        "category": read_choice("Select category:", CATEGORIES),
        "description": read_text("Description (colour, brand, marks): "),
        "location": read_text("Location "
                              + ("lost: " if status == "Lost" else "found: ")),
        "date": date.today().isoformat(),
        "reporter_name": read_text("Your name: "),
        "contact": read_text("Contact (phone/email): "),
        "status": status,
    }
    items.append(record)
    save_items(items)
    print(f"Record saved successfully. Item ID = {new_id}")


def print_item(item):
    print("-" * 50)
    print(f"ID          : {item['id']}")
    print(f"Item        : {item['name']}  [{item['category']}]")
    print(f"Description : {item['description']}")
    print(f"Location    : {item['location']}")
    print(f"Date        : {item['date']}")
    print(f"Status      : {item['status']}")
    print(f"Contact     : {item['reporter_name']} ({item['contact']})")


def display_items(items, heading="ALL RECORDS"):
    print(f"\n=== {heading} ===")
    if not items:
        print("No records to show.")
        return
    for item in items:
        print_item(item)
    print("-" * 50)
    print(f"Total records: {len(items)}")


def display_by_status(items):
    status = read_choice("Show which records?", STATUSES)
    display_items([i for i in items if i["status"] == status],
                  f"{status.upper()} ITEMS")


def search_items(items):
    print("\n--- SEARCH ---")
    keyword = read_text("Enter item name or category to search: ").lower()
    results = [i for i in items
               if keyword in i["name"].lower()
               or keyword in i["category"].lower()]
    display_items(results, f"SEARCH RESULTS FOR '{keyword}'")


def update_status(items):
    print("\n--- UPDATE STATUS ---")
    item = find_by_id(items, read_id())
    if item is None:
        print("No record found with that ID.")
        return
    print(f"Current status of '{item['name']}': {item['status']}")
    item["status"] = read_choice("Select new status:", STATUSES)
    save_items(items)
    print("Status updated successfully.")


def delete_item(items):
    print("\n--- DELETE RECORD ---")
    item = find_by_id(items, read_id())
    if item is None:
        print("No record found with that ID.")
        return
    confirm = input(f"Delete '{item['name']}' (ID {item['id']})? (y/n): ")
    if confirm.strip().lower() == "y":
        items.remove(item)
        save_items(items)
        print("Record deleted.")
    else:
        print("Deletion cancelled.")


# -------------------------------- Menu --------------------------------- #
MENU = """
========================================
     COLLEGE LOST-AND-FOUND SYSTEM
========================================
 1. Report a lost item
 2. Register a found item
 3. Display all records
 4. Display records by status
 5. Search by item name or category
 6. Update item status
 7. Delete an item record
 8. Exit
========================================"""


def main():
    items = load_items()
    while True:
        print(MENU)
        choice = input("Enter your choice (1-8): ").strip()
        if choice == "1":
            add_item(items, "Lost")
        elif choice == "2":
            add_item(items, "Found")
        elif choice == "3":
            display_items(items)
        elif choice == "4":
            display_by_status(items)
        elif choice == "5":
            search_items(items)
        elif choice == "6":
            update_status(items)
        elif choice == "7":
            delete_item(items)
        elif choice == "8":
            print("Thank you for using the Lost-and-Found System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed.")