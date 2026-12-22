
import json
from pathlib import Path
from datetime import datetime

DATA_FILE = Path("inquiries.json")


def load_inquiries():
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_inquiries(inquiries):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(inquiries, file, ensure_ascii=False, indent=2)


def add_inquiry(name, message):
    inquiries = load_inquiries()

    inquiry = {
        "id": len(inquiries) + 1,
        "name": name,
        "message": message,
        "created_at": datetime.now().isoformat(
            timespec="seconds"
        ),
        "status": "unresolved"
    }

    inquiries.append(inquiry)
    save_inquiries(inquiries)

    print("Inquiry registered successfully.")


def list_inquiries():
    inquiries = load_inquiries()

    if not inquiries:
        print("No inquiries found.")
        return

    for inquiry in inquiries:
        print("-" * 40)
        print(f"ID: {inquiry['id']}")
        print(f"Name: {inquiry['name']}")
        print(f"Message: {inquiry['message']}")
        print(f"Status: {inquiry['status']}")


def main():
    while True:
        print("\n=== CDR Inquiry Manager ===")
        print("1. Add inquiry")
        print("2. List inquiries")
        print("3. Exit")

        choice = input("Select: ")

        if choice == "1":
            name = input("Customer name: ")
            message = input("Inquiry message: ")
            add_inquiry(name, message)

        elif choice == "2":
            list_inquiries()

        elif choice == "3":
            break

        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()
