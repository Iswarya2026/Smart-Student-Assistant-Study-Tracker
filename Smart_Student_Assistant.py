
# SMART STUDENT ASSISTANT & STUDY TRACKER

name = "Not Registered"
course = "Not Registered"
tasks = []
total_study_time = 0


def display_welcome():
    print("======================================")
    print("  SMART STUDENT ASSISTANT")
    print("       & STUDY TRACKER")
    print("======================================")
    print("Welcome! Let's organize your studies.")


def display_menu():
    print("\n========== MAIN MENU ==========")
    print("1. Student Registration")
    print("2. Manage Study Tasks")
    print("3. Study Time Tracker")
    print("4. View Study Progress")
    print("5. View All Tasks")
    print("6. Exit")


def student_registration():
    global name, course

    name = input("Enter Student Name: ")
    course = input("Enter Course Name: ")

    print("Student Registered Successfully!")


def manage_tasks():
    print("\n===== MANAGE STUDY TASKS =====")
    print("1. Add Task")
    print("2. Complete Task")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter Study Task: ")
        tasks.append({"task": task, "completed": False})
        print("Task Added Successfully!")

    elif choice == "2":
        if not tasks:
            print("No Study Tasks Found!")
            return

        print("\n===== PENDING TASKS =====")

        for i, task in enumerate(tasks, start=1):
            if not task["completed"]:
                print(i, ".", task["task"])

        num = int(input("Enter Task Number to Complete: "))

        if 1 <= num <= len(tasks):
            if tasks[num - 1]["completed"]:
                print("Task Already Completed!")
            else:
                tasks[num - 1]["completed"] = True
                print("Task Completed Successfully!")
        else:
            print("Invalid Task Number!")

    else:
        print("Invalid Choice!")


def study_time_tracker():
    global total_study_time

    minutes = int(input("Enter Study Time in Minutes: "))

    if minutes > 0:
        total_study_time += minutes
        print("Study Time Recorded Successfully!")
        print("Total Study Time:", total_study_time, "minutes")
    else:
        print("Enter Valid Study Time!")


def view_progress():
    completed = sum(1 for task in tasks if task["completed"])
    total = len(tasks)
    pending = total - completed

    if total > 0:
        percentage = (completed / total) * 100
    else:
        percentage = 0

    print("\n===== STUDY PROGRESS =====")
    print("Student Name:", name)
    print("Course:", course)
    print("Total Tasks:", total)
    print("Completed Tasks:", completed)
    print("Pending Tasks:", pending)
    print("Total Study Time:", total_study_time, "minutes")
    print("Task Completion:", round(percentage, 1), "%")


def view_tasks():
    print("\n===== ALL STUDY TASKS =====")

    if not tasks:
        print("No Study Tasks Found!")
        return

    for i, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(i, ".", task["task"], "-", status)


def main():
    display_welcome()

    while True:
        display_menu()

        choice = input("Enter Your Choice (1-6): ")

        if choice == "1":
            student_registration()

        elif choice == "2":
            manage_tasks()

        elif choice == "3":
            study_time_tracker()

        elif choice == "4":
            view_progress()

        elif choice == "5":
            view_tasks()

        elif choice == "6":
            print("\nThank You for Using Smart Student Assistant!")
            print("Keep Learning and Keep Growing!")
            break

        else:
            print("Invalid Choice! Please Select 1 to 6.")


main()
