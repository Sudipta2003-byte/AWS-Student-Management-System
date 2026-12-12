
import database as database

database.create_table()


def main():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                sid = input("Student ID: ")
                name = input("Student Name: ")
                course = input("Course: ")

                database.add_student(sid, name, course)
                print("Student added successfully!")

            elif choice == "2":
                students = database.view_students()

                if not students:
                    print("No student records found.")

                for student in students:
                    print(student)

            elif choice == "3":
                sid = input("Enter Student ID: ")
                student = database.search_student(sid)
                print(student if student else "Student not found.")

            elif choice == "4":
                sid = input("Enter Student ID: ")
                name = input("New Name: ")
                course = input("New Course: ")

                result = database.update_student(sid, name, course)
                print("Updated!" if result else "Student not found.")

            elif choice == "5":
                sid = input("Enter Student ID: ")
                result = database.delete_student(sid)
                print("Deleted!" if result else "Student not found.")

            elif choice == "6":
                print("Application closed.")
                break

            else:
                print("Invalid choice!")

        except Exception as error:
            print("Operation failed:", error)


if __name__ == "__main__":
    main()
