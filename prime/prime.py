import math

def check_prime(number):
    if number <= 1:
        return False
   
    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i == 0:
            return False 
            
    return True  


def main():
    try:
        user_input = int(input("Enter number: "))
        
        if check_prime(user_input):
            print(f"{user_input} is Prime.")
        else:
            print(f"{user_input} is Not Prime.")
            
    except ValueError:
        print("Error: Enter an integer!")


if __name__ == "__main__":
    main()
