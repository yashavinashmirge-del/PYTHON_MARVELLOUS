# Q5. Write a program which accepts marks
# and displays grade.


def DisplayGrade(marks):

    
    if marks < 0 or marks > 100:
        print("Invalid Marks")

    elif marks >= 75:
        print("Distinction")

    elif marks >= 60:
        print("First Class")

    elif marks >= 50:
        print("Second Class")

    else:
        print("Fail")


marks = float(input("Enter marks: "))


DisplayGrade(marks)