# Q2. Write a program which accepts one number
# and prints count of digits in that number.


def CountDigits(num):

    
    num = abs(num)

  
    count = 0


    while num > 0:

      
        num = num // 10

      
        count = count + 1

   
    if count == 0:
        count = 1

   
    print("Number of Digits:", count)



num = int(input("Enter a number: "))


CountDigits(num)