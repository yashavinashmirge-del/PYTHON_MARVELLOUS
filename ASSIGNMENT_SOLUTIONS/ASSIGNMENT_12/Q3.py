# Q3. Write a program which accepts one number
# and checks whether it is perfect number or not.

def ChkPerfect(num):

    sum = 0

    for i in range(1, num):

        if num % i == 0:
            sum = sum + i

    if num > 1 and sum == num:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")


num = int(input("Enter a number: "))

# Function call
ChkPerfect(num)