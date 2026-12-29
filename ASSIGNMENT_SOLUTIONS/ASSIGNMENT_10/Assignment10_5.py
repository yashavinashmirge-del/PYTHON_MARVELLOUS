# Write a program which accepts one number and prints all odd numbers till that number.

def print_odd_numbers(n):
    for i in range(1, n + 1, 2):
        print(i, end=' ')

def main():
        number = int(input("Enter a number: "))
        print_odd_numbers(number)
    
if __name__ == "__main__":
    main()