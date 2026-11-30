name = input("What is your name? ")
print("Hello, " + name + "!")

#separators and end parameters
print("Hello", name, "!", sep="---", end="\n")

#using quotes in strings
print("She said, \"Hello!\"")

#formatting strings
age = 25
print(f"I am {age} years old.")

#Strip whitespace from strings
name = name.strip()
print(f"Hello, {name}!")