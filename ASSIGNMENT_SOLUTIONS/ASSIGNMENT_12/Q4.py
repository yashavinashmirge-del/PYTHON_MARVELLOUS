# Q4. Write a program which accepts one number
# and prints binary equivalent.

def DisplayBinary(num):

    binary = bin(num)

    binary = binary[2:]

    print("Binary Equivalent:", binary)

num = int(input("Enter a number: "))

DisplayBinary(num)