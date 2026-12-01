x = int(input("Enter a number: "))
y = int(input("Enter another number: "))

if x < y:
    print("x is less than y")
elif x > y:
    print("x is greater than y")
else:
    print("x is equal to y")

# using or operator
if x < y or x > y:
    print("x is not equal to y")

# using and operator

score = int(input("Enter your score: "))
if score >= 90 and score <= 100:
    print("You got an A")  
elif score >= 80 and score < 90:
    print("You got a B")
elif score >= 70 and score < 80:
    print("You got a C")
else:
    print("You need to improve your score")