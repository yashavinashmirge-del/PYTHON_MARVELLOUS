# Q5. Write a program which accepts one number
# and prints that many numbers in reverse order.

def DisplayReverse(num):

   
    for i in range(num, 0, -1):
        print(i, end=" ")



num = int(input("Enter a number: "))

# Function call
DisplayReverse(num)