def main():
    Ans = 0
    try:
        print("Enter first number : ")
        No1 = int(input())

        print("Enter second number : ")
        No2 = int(input())

        Ans = No1 / No2

    except ZeroDivisionError:
        print("Unable to devide by zero")

    except ValueError:
        print("Unable to devide with non integer value")

    else:
        print("Division is : ",Ans)

    finally:
        print("Inside finally block")

if __name__ == "__main__":
    main()