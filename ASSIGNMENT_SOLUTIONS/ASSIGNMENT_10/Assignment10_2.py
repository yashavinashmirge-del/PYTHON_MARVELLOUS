#  Write a program which accepts one number and prints sum of first N natural numbers.
# Input: 5
# Output: 15

def SumOfNaturalNumbers(num):
    sum = 0
    for i in range(1, num + 1):
        sum += i
    print(sum) 
    
def main():
    No = int(input("ENTER THE NUMBER OF NATURAL NUMBERS : "))
    Ans = SumOfNaturalNumbers(No)
    
if __name__ =="__main__":
    main() 