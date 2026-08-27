import os

FILENAME = "students.txt"
BACKUP_FILE = "students_backup.txt"
FIELD_NAMES = ("ID", "Name", "Age", "Class", "Marks", "Grade")


class Student:
    def __init__(self, student_id, name, age, class_name, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.class_name = class_name
        self.marks = marks
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        try:
            marks = float(self.marks)
        except ValueError:
            return "N/A"

        if marks >= 90:
            return "A+"
        elif marks >= 80:
            return "A"
        elif marks >= 70:
            return "B+"
        elif marks >= 60:
            return "B"
        elif marks >= 50:
            return "C"
        return "F"

    def to_dict(self):
        return {
            "ID": self.student_id,
            "Name": self.name,
            "Age": self.age,
            "Class": self.class_name,
            "Marks": str(self.marks),
            "Grade": self.grade,
        }

    def to_record(self):
        return "{}|{}|{}|{}|{}|{}\n".format(
            self.student_id,
            self.name,
            self.age,
            self.class_name,
            self.marks,
            self.grade,
        )


def ensure_file_exists():
    if not os.path.exists(FILENAME):
        open(FILENAME, "w").close()


def load_records():
    ensure_file_exists()
    records = []
    with open(FILENAME, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            parts = line.split("|")
            if len(parts) == 6:
                record = {
                    "ID": parts[0],
                    "Name": parts[1],
                    "Age": parts[2],
                    "Class": parts[3],
                    "Marks": parts[4],
                    "Grade": parts[5],
                }
                records.append(record)
    return records


def save_records(records):
    with open(FILENAME, "w", encoding="utf-8") as file:
        for record in records:
            file.write(
                "{}|{}|{}|{}|{}|{}\n".format(
                    record["ID"],
                    record["Name"],
                    record["Age"],
                    record["Class"],
                    record["Marks"],
                    record["Grade"],
                )
            )


def display_record(record):
    print("Student ID : {}".format(record["ID"]))
    print("Name       : {}".format(record["Name"]))
    print("Age        : {}".format(record["Age"]))
    print("Class      : {}".format(record["Class"]))
    print("Marks      : {}".format(record["Marks"]))
    print("Grade      : {}".format(record["Grade"]))



def add_student():
    records = load_records()
    student_id = input("Enter Student ID: ").strip()
    if any(record["ID"] == student_id for record in records):
        print("Student ID already exists. Please use a unique ID.")
        return

    name = input("Enter Student Name: ").strip()
    age = input("Enter Age: ").strip()
    class_name = input("Enter Class: ").strip()
    marks = input("Enter Marks: ").strip()

    student = Student(student_id, name, age, class_name, marks)
    records.append(student.to_dict())
    save_records(records)
    print("Student added successfully.")


def view_all_students():
    records = load_records()
    if not records:
        print("No student records found.")
        return

    print("\nAll Student Records")
    print("------------------------------------")
    for record in records:
        display_record(record)


def search_student():
    records = load_records()
    if not records:
        print("No student records found.")
        return

    choice = input("Search by 1) Student ID or 2) Student Name? Enter 1 or 2: ").strip()
    if choice == "1":
        student_id = input("Enter Student ID: ").strip()
        found = [record for record in records if record["ID"] == student_id]
    elif choice == "2":
        name = input("Enter Student Name: ").strip().lower()
        found = [record for record in records if record["Name"].lower() == name]
    else:
        print("Invalid choice.")
        return

    if not found:
        print("Student not found.")
    else:
        for record in found:
            display_record(record)


def update_student():
    records = load_records()
    if not records:
        print("No student records found.")
        return

    student_id = input("Enter Student ID to update: ").strip()
    for record in records:
        if record["ID"] == student_id:
            print("Leave blank to keep the current value.")
            new_name = input("New Name [{}]: ".format(record["Name"])).strip()
            new_age = input("New Age [{}]: ".format(record["Age"])).strip()
            new_class = input("New Class [{}]: ".format(record["Class"])).strip()
            new_marks = input("New Marks [{}]: ".format(record["Marks"])).strip()

            if new_name:
                record["Name"] = new_name
            if new_age:
                record["Age"] = new_age
            if new_class:
                record["Class"] = new_class
            if new_marks:
                record["Marks"] = new_marks
                temp_student = Student(record["ID"], record["Name"], record["Age"], record["Class"], record["Marks"])
                record["Grade"] = temp_student.grade

            save_records(records)
            print("Student record updated successfully.")
            return

    print("Student ID not found.")


def delete_student():
    records = load_records()
    if not records:
        print("No student records found.")
        return

    student_id = input("Enter Student ID to delete: ").strip()
    updated_records = [record for record in records if record["ID"] != student_id]
    if len(updated_records) == len(records):
        print("Student ID not found.")
        return

    save_records(updated_records)
    print("Student record deleted successfully.")


def show_topper():
    records = load_records()
    if not records:
        print("No student records found.")
        return

    try:
        topper = max(records, key=lambda record: float(record["Marks"]))
    except ValueError:
        print("Unable to determine topper due to invalid marks.")
        return

    print("\nTopper Details")
    print("------------------------------------")
    display_record(topper)


def show_statistics():
    records = load_records()
    if not records:
        print("No student records found.")
        return

    marks_list = []
    for record in records:
        try:
            marks_list.append(float(record["Marks"]))
        except ValueError:
            continue

    if not marks_list:
        print("No valid marks available for statistics.")
        return

    total_students = len(records)
    highest_marks = max(marks_list)
    lowest_marks = min(marks_list)
    average_marks = sum(marks_list) / len(marks_list)
    passed = sum(1 for mark in marks_list if mark >= 50)
    failed = sum(1 for mark in marks_list if mark < 50)

    print("\nStudent Statistics")
    print("------------------------------------")
    print("Total students    : {}".format(total_students))
    print("Highest marks     : {}".format(highest_marks))
    print("Lowest marks      : {}".format(lowest_marks))
    print("Average marks     : {:.2f}".format(average_marks))
    print("Students passed   : {}".format(passed))
    print("Students failed   : {}".format(failed))


def sort_records():
    records = load_records()
    if not records:
        print("No student records found.")
        return

    print("Sort by:\n1. Student Name\n2. Student ID\n3. Marks")
    choice = input("Enter choice: ").strip()
    if choice == "1":
        sorted_records = sorted(records, key=lambda record: record["Name"].lower())
    elif choice == "2":
        sorted_records = sorted(records, key=lambda record: record["ID"])
    elif choice == "3":
        sorted_records = sorted(records, key=lambda record: float(record["Marks"]) if record["Marks"].replace('.', '', 1).isdigit() else 0.0)
    else:
        print("Invalid choice.")
        return

    print("\nSorted Records")
    print("------------------------------------")
    for record in sorted_records:
        display_record(record)


def backup_records():
    ensure_file_exists()
    with open(FILENAME, "r", encoding="utf-8") as source:
        data = source.read()
    with open(BACKUP_FILE, "w", encoding="utf-8") as backup:
        backup.write(data)
    print("Backup created successfully in {}.".format(BACKUP_FILE))


def add_sample_students():
    """Add a few sample Student objects to the records file.
    Will not overwrite existing students with the same ID.
    """
    records = load_records()

    sample = [
        Student("S001", "Alice Johnson", "15", "10A", "92"),
        Student("S002", "Bob Smith", "14", "9B", "85"),
        Student("S003", "Charlie Lee", "16", "11C", "76"),
        Student("S004", "Diana Patel", "15", "10A", "68"),
        Student("S005", "Ethan Brown", "14", "9B", "48"),
    ]

    existing_ids = {r["ID"] for r in records}
    added = 0
    for s in sample:
        if s.student_id in existing_ids:
            continue
        records.append(s.to_dict())
        added += 1

    if added:
        save_records(records)
        print(f"Added {added} sample student(s) to {FILENAME}.")
    else:
        print("No sample students were added (IDs already exist).")


def main_menu():
    while True:
        print("\n=====================================")
        print("STUDENT RECORD MANAGEMENT")
        print("=====================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Show Topper")
        print("7. Show Statistics")
        print("8. Sort Records")
        print("9. Backup Records")
        print("11. Add Sample Students")
        print("10. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            show_topper()
        elif choice == "7":
            show_statistics()
        elif choice == "8":
            sort_records()
        elif choice == "9":
            backup_records()
        elif choice == "11":
            add_sample_students()
        elif choice == "10":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 10.")


if __name__ == "__main__":
    main_menu()
