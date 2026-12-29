# Write a program which contains one function ChkGreater() that accepts two numbers
# and prints the greater number.
# Input: 10 20
# Output: 20 is greater 

def ChkGreater(num1, num2):
    if num1 > num2:
        print("Number 1 is greater",num1)
    elif num2 > num1:
        print("Number 2 is greater",num2)
    else:
        print("Both numbers are equal")
        
def main():
    
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    ChkGreater(No1, No2)
    
    
if __name__ == "__main__":
    main()