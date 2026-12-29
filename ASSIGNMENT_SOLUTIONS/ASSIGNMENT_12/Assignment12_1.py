# Q1. Write a program which accepts length and width
# of rectangle and prints area.


def AreaRectangle(length, width):

    
    area = length * width

   
    print("Area of Rectangle:", area)



length = float(input("Enter length: "))
width = float(input("Enter width: "))


AreaRectangle(length, width)