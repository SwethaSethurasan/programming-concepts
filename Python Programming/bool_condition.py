#bool condition

def main():
    number = int(input("Enter a number: "))
    if is_even(number):
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")

def is_even(num):
    
    return num % 2 == 0  # This will return True if num is even, otherwise False
    
    # return True if num % 2 == 0 else False
    
    # if num % 2 == 0:
    #     return True
    # else:
    #     return False

if __name__ == "__main__":
    main()