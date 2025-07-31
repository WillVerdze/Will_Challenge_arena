student_gradebook = {}
def add_new_student(name):
    if name not in student_gradebook:
        student_gradebook[name] = []
        print("Name added")
    else:
        print(f"Student {name} already exists in book")
    
def add_new_grade_existing_student(name, grade):
    if name in student_gradebook:
        student_gradebook[name].append(grade)
        print("grade added")
    else:
        print("Name does not exist")

def average(name):
    if name in student_gradebook and student_gradebook[name]:
        scores = (student_gradebook[name])
        return sum(scores)/len(scores)
    else:
        return None

def grading_system(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return"F"
    
    

def view_average_grade(name):
    if name in student_gradebook:
        print(f"{name}'s Grades\n")
        grades = student_gradebook[name]
        print(f"Grades: {','.join(str(g) for g in grades)}")
        avr = average(name)
        letter_grade = grading_system(avr)
        if avr is not None:
            print(f"Average = {avr}\n Grade: {letter_grade}") 
        else:
            print("Name not found in records")
    else:
        print(f"{name} not found in records")
    return 0
             
def view_statistics(student_gradebook):
    if not student_gradebook:
        print("⚠️ No students in gradebook.")
        return "No students"

    # Flatten all grades into a single list
    all_grades = [grade for grades in student_gradebook.values() for grade in grades]
    
    if not all_grades:
        print("No grades recorded for the class yet.")
        return "No grades"

    class_avg = sum(all_grades) / len(all_grades)
    top_student = max(student_gradebook, key=lambda s: average(s) or 0)
    low_student = min(student_gradebook, key=lambda s: average(s) or 0)
    
    grade_distribution = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}

    for name, grades in student_gradebook.items():
        if grades:  # Only if student has grades
            avg_score = average(name)
            letter = grading_system(avg_score)
            grade_distribution[letter] += 1

    print("\n=== CLASS STATISTICS ===")
    print(f"Class Average       : {class_avg:.2f}")
    print(f"Top Student         : {top_student} ({average(top_student):.2f})")
    print(f"Lowest Student      : {low_student} ({average(low_student):.2f})")
    print("Letter Grade Distribution:")
    for letter, count in grade_distribution.items():
        print(f" {letter}: {count} student(s)")
    
    return None



print("=== STUDENT GRADEBOOK MANAGER ===")
print("\n1. Add Student\n 2. Add Grade \n 3. View Student Report\n 4. Class Statistics\n 5. Exit")
# choice = int(input(("What is your choice(Only eter the number of the choice): ")))
while True:
    choice = input(("What is your choice(Only enter the number of the choice): "))
    if choice == "1":
        name = input("Enter Student name: ")
        add_new_student(name) 
    elif choice == "2":
        name = input("Enter Student name to exit their score: ")
        # course = input("Enter course: ")
        grades = int(input("Enter new scores: "))
        add_new_grade_existing_student(name, grades)
    elif choice == "3":
        name = input("Enter Student name to exit their score: ")
        viewig = view_average_grade(name)
        print(f"{viewig}")
    elif choice == "4":
        stats= view_statistics(student_gradebook)
        print(f"Class Statistics\n {stats}")
    else:
        print("We are done")
        break