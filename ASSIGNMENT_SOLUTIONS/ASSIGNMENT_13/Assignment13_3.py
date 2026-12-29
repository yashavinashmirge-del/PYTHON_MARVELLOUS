# Q3. Write a program which accepts one number
# and prints sum of digits.


def SumDigits(num):

   
    num = abs(num)

  
    sum = 0

 
    while num > 0:

       
        digit = num % 10

      
        sum = sum + digit

       
        num = num // 10

    
    print("Sum of Digits:", sum)


num = int(input("Enter a number: "))


SumDigits(num)