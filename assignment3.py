def load_students(filename):
    students = {}

    try:
        file = open(filename, "r")

        for line in file:
            line = line.strip()

            if line != "":
                parts = line.split(",")

                student_id = parts[0]
                last_name = parts[1]
                first_name = parts[2]
                major = parts[3]
                gpa = parts[4]

                students[student_id] = [last_name, first_name, major, gpa]

        file.close()

    except FileNotFoundError:
        print("File not found.")

    return students


def search_by_last_name(students):
    search_name = input("Enter last name to search for: ")

    found = False

    for student_id in students:
        last_name = students[student_id][0]
        first_name = students[student_id][1]
        major = students[student_id][2]
        gpa = students[student_id][3]

        if last_name.lower() == search_name.lower():
            print(student_id, last_name, first_name, major, gpa)
            found = True

    if not found:
        print("No student found with that last name.")


def search_by_major(students):
    search_major = input("Enter major to search for: ")

    found = False

    for student_id in students:
        last_name = students[student_id][0]
        first_name = students[student_id][1]
        major = students[student_id][2]
        gpa = students[student_id][3]

        if major.lower() == search_major.lower():
            print(student_id, last_name, first_name, major, gpa)
            found = True

    if not found:
        print("No student found with that major.")


def main():
    students = load_students("students.txt")

    choice = ""

    while choice != "3":
        print()
        print("Choose an option:")
        print("1) Search by Last Name")
        print("2) Search by Major")
        print("3) Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            search_by_last_name(students)
        elif choice == "2":
            search_by_major(students)
        elif choice == "3":
            print("Goodbye!")
        else:
            print("Invalid option. Please try again.")


main()