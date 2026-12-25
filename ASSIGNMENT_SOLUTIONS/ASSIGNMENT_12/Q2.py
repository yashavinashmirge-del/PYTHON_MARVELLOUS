# Q2. Write a program which accepts radius of circle
# and prints area of circle.

def AreaCircle(radius):

    area = 3.14 * radius * radius

    print("Area of Circle:", area)


radius = float(input("Enter radius: "))

AreaCircle(radius)