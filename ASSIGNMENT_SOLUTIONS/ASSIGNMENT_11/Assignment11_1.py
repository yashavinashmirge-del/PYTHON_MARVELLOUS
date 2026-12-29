# Q1. Write a program which accepts one character
# and checks whether it is vowel or consonant.


def ChkVowel(ch):

    
    if ch.lower() in "aeiou":
        print("Vowel")
    else:
        print("Consonant")


ch = input("Enter a character: ")


ChkVowel(ch)