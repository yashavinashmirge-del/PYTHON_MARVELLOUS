""" Write a program which accepts one number and prints multiplication table of that
number.
Input: 4
Output:
4 8 12 16 20 24 28 32 36 40 """

def Multiplication(num):
    
    for i in range (1,11,1):
        result = num * i
        print(result, end = " ")

def main():
    No = int(input("ENTER THE NUMBER OF MULTIPLICATION TABLE : "))
    Ans = Multiplication(No)

if __name__ =="__main__":
    main()