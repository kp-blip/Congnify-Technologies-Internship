
import json
import os

FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "records.json")


def load_records():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read the records file.")
        return []


def save_records(records):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)


def add_record():
    print("\n--- Add New Record ---")

    name = input("Enter name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return

    email = input("Enter email: ").strip()
    if not email:
        print("Email cannot be empty!")
        return

    records = load_records()

    new_record = {
        "id": max((r.get("id", 0) for r in records), default=0) + 1,
        "name": name,
        "email": email
    }

    records.append(new_record)
    save_records(records)

    print("Record added successfully!")


def view_records():
    print("\n--- All Records ---")

    records = load_records()

    if not records:
        print("No records found.")
        return

    for record in records:
        print(f"\nID: {record['id']}")
        print(f"Name: {record['name']}")
        print(f"Email: {record['email']}")


def search_record():
    print("\n--- Search Record ---")

    records = load_records()
    search_id = input("Enter record ID to search: ").strip()

    if not search_id.isdigit():
        print("Please enter a valid numeric ID.")
        return

    for record in records:
        if record["id"] == int(search_id):
            print("\nRecord Found!")
            print(f"ID: {record['id']}")
            print(f"Name: {record['name']}")
            print(f"Email: {record['email']}")
            return

    print("Record not found!")


def update_record():
    print("\n--- Update Record ---")

    records = load_records()
    record_id = input("Enter record ID to update: ").strip()

    if not record_id.isdigit():
        print("Please enter a valid numeric ID.")
        return

    for record in records:
        if record["id"] == int(record_id):
            new_name = input("Enter new name (blank to keep current): ").strip()
            new_email = input("Enter new email (blank to keep current): ").strip()

            if new_name:
                record["name"] = new_name

            if new_email:
                record["email"] = new_email

            save_records(records)
            print("Record updated successfully!")
            return

    print("Record not found!")


def delete_record():
    print("\n--- Delete Record ---")

    records = load_records()
    record_id = input("Enter record ID to delete: ").strip()

    if not record_id.isdigit():
        print("Please enter a valid numeric ID.")
        return

    for record in records:
        if record["id"] == int(record_id):
            records.remove(record)
            save_records(records)
            print("Record deleted successfully!")
            return

    print("Record not found!")


def main():
    while True:
        print("\n================================")
        print("       FILE-BASED CRUD APP")
        print("================================")
        print("1. Add Record")
        print("2. View Records")
        print("3. Search Record")
        print("4. Update Record")
        print("5. Delete Record")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            add_record()
        elif choice == "2":
            view_records()
        elif choice == "3":
            search_record()
        elif choice == "4":
            update_record()
        elif choice == "5":
            delete_record()
        elif choice == "6":
            print("\nThank you for using File-Based CRUD App!")
            break
        else:
            print("Invalid choice! Please select between 1 and 6.")


if __name__ == "__main__":
    main()
