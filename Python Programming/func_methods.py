#define functions

def greet():
    print("hello")

name = input("What's your name? ")
greet()

#define functions with parameters

def greet(to):
    print(f"hello, {to}!")

name = input("What's your name? ")
greet(name)

#define functions with defaultparameters

def greet(to="world"):
    print(f"hello, {to}!")

name = input("What's your name? ")
greet()