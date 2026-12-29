# Write a program which accepts one number and prints cube of that number.


def CubeOfNumber(num):
    return (num*num*num)

def main():
    No = int(input("ENTER THE NUMBER THAT U WANT TO HAVE CUBE OF : "))
    Ans = 0
    Ans = CubeOfNumber(No)
    print("CUBE OF THE GIVEN NUMBER IS : ",Ans)

if __name__ == "__main__":
    main()