import os

FILE_NAME = "student_grades.txt"


class Student:
    def __init__(self, name, student_id, test1, test2, test3):
        self.name = name
        self.id = student_id
        self.test1 = test1
        self.test2 = test2
        self.test3 = test3
        self.average = self.calculate_average()
        self.grade = self.calculate_grade()

    def calculate_average(self):
        return (self.test1 + self.test2 + self.test3) / 3

    def calculate_grade(self):
        if self.average >= 90:
            return "A"
        elif self.average >= 80:
            return "B"
        elif self.average >= 70:
            return "C"
        elif self.average >= 60:
            return "D"
        return "F"

    def format_scores(self):
        return (
            f"{self.test1:.2f} {self.test2:.2f} {self.test3:.2f} "
            f"{self.average:.2f} {self.grade}"
        )

    def to_row(self):
        return (
            f"{self.name:<15} {self.id:<10} {self.test1:>8.2f} {self.test2:>8.2f} "
            f"{self.test3:>8.2f} {self.average:>8.2f} {self.grade:>6}"
        )


def read_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Please enter a valid number for the score.")


def load_records():
    records = []
    if not os.path.exists(FILE_NAME):
        print(f"No existing file found. A new file will be created as '{FILE_NAME}'.")
        return records

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue
                try:
                    name, student_id, test1, test2, test3, average, grade = line.split("|")
                    student = Student(
                        name,
                        student_id,
                        float(test1),
                        float(test2),
                        float(test3),
                    )
                    student.average = float(average)
                    student.grade = grade
                    records.append(student)
                except ValueError:
                    print(
                        f"Warning: skipping invalid record on line {line_number} in {FILE_NAME}."
                    )
    except OSError as e:
        print(f"Error reading {FILE_NAME}: {e}")

    return records


def save_records(records):
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            for student in records:
                file.write(
                    f"{student.name}|{student.id}|{student.test1}|{student.test2}|{student.test3}|{student.average:.2f}|{student.grade}\n"
                )
        print(f"Records successfully saved to {FILE_NAME}.")
    except OSError as e:
        print(f"Error saving to {FILE_NAME}: {e}")


def add_student(records):
    print("\nAdd a New Student")
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()

    if not name or not student_id:
        print("Name and ID cannot be blank.")
        return

    test1 = read_float("Enter Test 1 score: ")
    test2 = read_float("Enter Test 2 score: ")
    test3 = read_float("Enter Test 3 score: ")

    student = Student(name, student_id, test1, test2, test3)
    records.append(student)
    save_records(records)
    print(f"Student {name} added successfully.")


def display_students(records):
    if not records:
        print("\nNo student records available.")
        return

    print("\nStudent Records")
    print("-" * 110)
    print(
        f"{'Name':<15} {'ID':<10} {'Test 1':>8} {'Test 2':>8} {'Test 3':>8} {'Average':>8} {'Grade':>6}"
    )
    print("-" * 110)
    for student in records:
        print(student.to_row())
    print("-" * 110)


def search_student(records):
    search_term = input("Enter student name to search: ").strip().lower()
    if not search_term:
        print("Search term cannot be blank.")
        return

    found = False
    for student in records:
        if search_term == student.name.lower():
            print("\nStudent found:")
            print(f"Name: {student.name}")
            print(f"ID: {student.id}")
            print(f"Test 1: {student.test1:.2f}")
            print(f"Test 2: {student.test2:.2f}")
            print(f"Test 3: {student.test3:.2f}")
            print(f"Average: {student.average:.2f}")
            print(f"Grade: {student.grade}")
            found = True
            break

    if not found:
        print("\nNo student found with that name.")


def display_statistics(records):
    if not records:
        print("\nNo student records available.")
        return

    averages = [student.average for student in records]
    highest = max(averages)
    lowest = min(averages)
    class_average = sum(averages) / len(averages)

    print("\nClass Statistics")
    print(f"Highest Average: {highest:.2f}")
    print(f"Lowest Average:  {lowest:.2f}")
    print(f"Class Average:   {class_average:.2f}")


def main():
    records = load_records()

    while True:
        print("\nStudent Grade Menu")
        print("1. Add new student")
        print("2. Display all students")
        print("3. Search student by name")
        print("4. Display class statistics")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(records)
        elif choice == "2":
            display_students(records)
        elif choice == "3":
            search_student(records)
        elif choice == "4":
            display_statistics(records)
        elif choice == "5" or choice.upper() == "ESC":
            print("\nExiting program...")
            break
        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()

