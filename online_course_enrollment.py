courses = {
    "python":{
        "information":("Dr.Kumar",37),
        "students":set()
    },
    "Datascience":{
        "information":("Dr.gowtham",43),
        "students":set()
    },
    "Cloudengineer":{
        "information":("Dr.Malar",32),
        "students":set()
    }
}

def show_courses():
    print("Available Courses:")
    for course in courses:
        mentor, duration = courses[course]["information"]
        print(course,"- Instructor:",mentor,"| Duration:",duration,"days")

def enroll_student():
    name = input("Enter student name: ")
    course = input("Enter course name: ")
    if course in courses:
        courses[course]["students"].add(name)
        print(name,"successfully enrolled in",course)
    else:
        print("Course not found!")

def show_students():
    course = input("Enter course name: ")
    if course in courses:
        students = courses[course]["students"]

        if len(students) > 0:
            print("Students enrolled in",course,":")
            for std in students:
                print(std)
        else:
            print("No students enrolled in this course")
    else:
        print("Course not found")

def total_students():
    tot = 0
    for course in courses:
        tot += len(courses[course]["students"])
    print("Total Students Enrolled:",tot)

def menu():
    while True:
        print("⇆⇆⇆⇆⇆⇆⇆ Online Course Enrollment System ⇆⇆⇆⇆⇆⇆⇆")
        print("1. Show Courses")
        print("2. Enroll Student")
        print("3. Show Students in Course")
        print("4. Total Students")
        print("5. Exit")
        print("⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆⇆")
        choice = input("Enter choice: ")
        if choice == "1":
            show_courses()
        elif choice == "2":
            enroll_student()
        elif choice == "3":
            show_students()
        elif choice == "4":
            total_students()
        elif choice == "5":
            print("Exiting University...")
            break
        else:
            print("Invalid choice")
menu()