# Q5. Write a program which accepts one number
# and checks whether it is palindrome or not.


def ChkPalindrome(num):

   
    original = num

    
    if num < 0:
        print("Not Palindrome")
        return

   
    reverse = 0


    while num > 0:


        digit = num % 10


        reverse = reverse * 10 + digit


        num = num // 10


    if original == reverse:
        print("Palindrome")
    else:
        print("Not Palindrome")



num = int(input("Enter a number: "))

ChkPalindrome(num)