# Write a program which accepts one number and prints all even numbers till that
 #number.
 #Input: 10
 #Output: 2 4 6 8 10
 
 
def print_even_numbers(n):
    
     for i in range(2, n + 1, 2):
         print(i, end=' ')
         
def main():
  
        number = int(input("Enter a number: "))
        print_even_numbers(number)
        
if __name__ == "__main__":
    main()
    