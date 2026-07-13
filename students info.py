students = []

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        age = input("Enter Age: ")

        students.append({"Name": name, "Age": age})
        print("Student Added!")

    elif choice == "2":
        if len(students) == 0:
            print("No Students Found!")
        else:
            for student in students:
                print(student)

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")