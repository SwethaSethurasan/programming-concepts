#define the scope of a variable in python

# def main():
#     name = input("What is your name? ")
#     print(greet(name))

# def greet(to):
#     return f"Hello, {to}!"

# main()

def main():
    x = int(input("Enter a number: "))
    print(f"x squared is {square(x)}")

def square(n):
    return n * n

if __name__ == "__main__":
    main()