# Write a program which accepts one number and prints square of that number.
# Input: 5
# Output: 25


def SquareOfNumber(num):
    return (num*num)

def  main():
    
    No = int(input("ENTER THE NUMBER THAT U WANT TO HAVE SQUARE OF : "))
    Ans = 0
    Ans = SquareOfNumber(No)
    print("SQUARE OF THE GIVEN NUMBER IS : ",Ans)

if __name__ =="__main__":
    main()