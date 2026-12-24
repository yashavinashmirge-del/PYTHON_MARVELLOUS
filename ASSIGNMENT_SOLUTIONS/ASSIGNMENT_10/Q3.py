"""Write a program which accepts one number and prints factorial of that number.
Input: 5
Output: 120"""

def factorial(num):
    sum = 0
    for i in range(1, num + 1):
        sum += i
    return sum

def main():
    No = int(input("ENTER THE NUMBER: "))
    Ans = factorial(No)
    print("SUM OF FIRST N NATURAL NUMBERS IS:", Ans)

if __name__ == "__main__":
    main()