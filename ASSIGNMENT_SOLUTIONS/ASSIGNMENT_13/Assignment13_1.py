# Q1. Write a program which accepts one number
# and checks whether it is prime or not.


def ChkPrime(num):

    
    if num < 2:
        print("Not a Prime Number")
        return

   
    for i in range(2, num):

       
        if num % i == 0:
            print("Not a Prime Number")
            return

   
    print("Prime Number")



num = int(input("Enter a number: "))


ChkPrime(num)