# Q2. Write a program which accepts one number
# and prints its factors.


def DisplayFactors(num):

    print("Factors are:")

   
    for i in range(1, num + 1):

        
        if num % i == 0:
            print(i, end=" ")



num = int(input("Enter a number: "))


DisplayFactors(num)