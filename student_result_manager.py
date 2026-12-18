student = {}

while True:
    print("\n-----STUDENT MANAGER APP-----")
    print("1. Add Student")
    print("2. View Students")
    print("3. check results")
    print("4. Delete Student")
    print("5. Exit")

    CHOICE = input("Enter your choice : ")

#Add Student
    if CHOICE == '1':
        name = input("Enter Student Name : ")
        marks = int(input("Enter Student Marks : "))
        student[name] = marks
        print(f"Student {name} added successfully!")

#View Students
    elif CHOICE == '2':
        if not student:
            print("No students found.")
        else:
            for name, marks in student.items():
                print(name, ":", marks)

#Check results
    elif CHOICE == '3':
        name = input("Enter Student Name: ")
        if name in student:
            marks = student[name]
            if marks >= 40:
                print("PASS")
            else:
                print("FAIL")

        else:
            print("Student not found.") 
    
#Delete Student

    elif CHOICE == '4':
        name = input("Enter Student Name to delete: ")
        if name in student:
            del student[name]
            print(f"Student {name} deleted successfully!")
        else:
            print("Student not found.")       

#exit
    elif CHOICE == '5':
        print("Exiting the program...")
        break
    else:
        print("Invalid choice. Please try again.")
        