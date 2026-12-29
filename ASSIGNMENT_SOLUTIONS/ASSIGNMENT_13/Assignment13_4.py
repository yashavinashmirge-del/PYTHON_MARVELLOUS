# Q4. Write a program which accepts one number
# and prints reverse of that number.


def ReverseNumber(num):

    sign = -1 if num < 0 else 1

    num = abs(num)

    reverse = 0

    while num > 0:

        digit = num % 10

        reverse = reverse * 10 + digit

        num = num // 10

    reverse = reverse * sign

    print("Reverse Number:", reverse)


num = int(input("Enter a number: "))

ReverseNumber(num)