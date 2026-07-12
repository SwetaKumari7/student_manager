student={}
while True:
    print("\n-----STUDENT MANAGER APP-----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Check Result") 
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")
    if choice == '1':
        name = input("Enter student name: ")
        marks = input("Enter student marks: ")
        student[name] = marks
        print(f"{marks} marks added successfully.")
        
    elif choice == '2':
        if not student:
            print("No students found.")
        else:
            print("Student List:")
            for name, marks in student.items():
                print(f"Name: {name}, Marks: {marks}")
    elif choice == '3':
        name = input("Enter student name: ")
        if name in student:
            print(f"Name: {name}, Marks: {student[name]}")
        else:
            print("Student not found.")
    elif choice == '4':
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")
        