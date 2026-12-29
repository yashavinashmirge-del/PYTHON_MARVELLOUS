# Q4. Write a program which accepts one number
# and prints that many numbers starting from 1.


def Display(num):

    
    for i in range(1, num + 1):
        print(i, end=" ")



num = int(input("Enter a number: "))


Display(num)