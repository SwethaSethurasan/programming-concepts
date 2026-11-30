#integers
x = int(input("What's x?"))
y = int(input("What's y?"))

z = x + y
print("The sum of", x, "and", y, "is", z)

#to print commas in numbers, use the format specifier
print(f"{z:,}")

#floats
a = float(input("What's a?"))
b = float(input("What's b?"))

#round to nearest integer
c = round(a + b)
print("The sum of", a, "and", b, "is", c)

#round to 2 decimal places
d = round(a + b, 2)
print("The sum of", a, "and", b, "is", d)

#round the division of two numbers to 2 decimal places
e = round(a / b, 2)
print("The division of", a, "and", b, "is", e)

#rounding to 2 decimal places using format specifier
print(f"{d:.2f}")