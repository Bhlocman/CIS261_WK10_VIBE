# Jamal Davis
# CIS261 - Week 10 VIBE Coding

FILE = "student_grades.txt"


class Student:
    def __init__(self, name, student_id, scores):
        self.name = name
        self.student_id = student_id
        self.scores = scores
        self.average = sum(scores) / 3
        self.grade = "F"
        for cutoff, letter in [(90, "A"), (80, "B"), (70, "C"), (60, "D")]:
            if self.average >= cutoff:
                self.grade = letter
                break


def score(text):
    value = float(text)
    if not 0 <= value <= 100:
        raise ValueError
    return value


def add_student(students):
    name = input("Enter student name: ").strip()
    sid = input("Enter student ID: ").strip()
    if not name or not sid or "|" in name + sid:
        print("Enter a name and ID without the | symbol.")
        return
    if sid in students:
        print("That ID is already in use.")
        return
    scores = []
    while len(scores) < 3:
        try:
            scores.append(score(input(f"Enter Test {len(scores) + 1} score: ")))
        except ValueError:
            print("Enter a number from 0 to 100.")
    students[sid] = Student(name, sid, scores)
    print(f"Student {name} added.")


def load_students():
    students = {}
    try:
        with open(FILE, encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue
                name, sid, t1, t2, t3, avg, grade = line.strip().split("|")
                if not name or not sid or sid in students:
                    raise ValueError
                scores = [score(t1), score(t2), score(t3)]
                students[sid] = Student(name, sid, scores)
    except FileNotFoundError:
        pass
    except (OSError, ValueError):
        print("Check student_grades.txt. The file was left unchanged.")
        return None
    return students


def save_students(students):
    try:
        with open(FILE, "w", encoding="utf-8") as file:
            for s in students.values():
                tests = "|".join(str(x) for x in s.scores)
                file.write(f"{s.name}|{s.student_id}|{tests}|{s.average:.2f}|{s.grade}\n")
        print("Records saved successfully.")
        return True
    except OSError as error:
        print("Could not save records:", error)
        return False


def display_records(records):
    if not records:
        print("Student not found.")
    for s in records:
        print(f"Student Name: {s.name}")
        print(f"Student ID: {s.student_id}")
        for number, value in enumerate(s.scores, 1):
            print(f"Test {number}: {value:.2f}")
        print(f"Average Score: {s.average:.2f}")
        print(f"Letter Grade: {s.grade}")
        print("-" * 40)


def display_table(records):
    if not records:
        print("No students found.")
        return
    print(f"{'Name':20} {'ID':10}   Test1   Test2   Test3  Average  Grade")
    print("-" * 70)
    for s in records:
        tests = " ".join(f"{x:7.2f}" for x in s.scores)
        print(f"{s.name:20} {s.student_id:10} {tests} {s.average:8.2f}  {s.grade}")


def statistics(students):
    averages = [s.average for s in students.values()]
    if not averages:
        print("No students found.")
        return
    print(f"Highest Average: {max(averages):.2f}")
    print(f"Lowest Average: {min(averages):.2f}")
    print(f"Class Average: {sum(averages) / len(averages):.2f}")


def main():
    students = load_students()
    if students is None:
        return
    while True:
        print("""
Student Record Management System
1. Add Student
2. View Student Record
3. Display All Students (Table)
4. Class Statistics
5. Search Student by Name
6. Save Records
7. Exit""")
        choice = input("Enter your choice: ").strip().upper()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            sid = input("Enter student ID: ").strip()
            display_records([students[sid]] if sid in students else [])
        elif choice == "3":
            display_table(students.values())
        elif choice == "4":
            statistics(students)
        elif choice == "5":
            key = input("Enter student name: ").strip().lower()
            display_records([s for s in students.values() if key and key in s.name.lower()])
        elif choice == "6":
            save_students(students)
        elif choice in ("7", "ESC", "\x1b"):
            if save_students(students):
                break
        else:
            print("Enter 1 through 7 or type ESC.")


if __name__ == "__main__":
    main()
