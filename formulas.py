# Python Expressions and Formula Program

# Input two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Arithmetic Operations
print("\n----- Arithmetic Operations -----")
print("Addition =", a + b)
print("Subtraction =", a - b)
print("Multiplication =", a * b)
print("Division =", a / b)
print("Floor Division =", a // b)
print("Modulus =", a % b)
print("Power =", a ** b)

# Relational Operators
print("\n----- Relational Operators -----")
print("a == b :", a == b)
print("a != b :", a != b)
print("a > b  :", a > b)
print("a < b  :", a < b)
print("a >= b :", a >= b)
print("a <= b :", a <= b)

# Logical Operators
print("\n----- Logical Operators -----")
print("(a > 0 and b > 0) =", a > 0 and b > 0)
print("(a > 0 or b > 0) =", a > 0 or b > 0)
print("not(a > b) =", not(a > b))

# Square and Cube
print("\n----- Square and Cube -----")
print("Square of a =", a * a)
print("Cube of a =", a * a * a)

# Average
print("\n----- Average -----")
average = (a + b) / 2
print("Average =", average)

# Rectangle
print("\n----- Rectangle -----")
length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))
area = length * breadth
perimeter = 2 * (length + breadth)
print("Area of Rectangle =", area)
print("Perimeter of Rectangle =", perimeter)

# Circle
print("\n----- Circle -----")
radius = float(input("Enter radius: "))
circle_area = 3.14 * radius * radius
circumference = 2 * 3.14 * radius
print("Area of Circle =", circle_area)
print("Circumference =", circumference)

# Simple Interest
print("\n----- Simple Interest -----")
p = float(input("Enter Principal: "))
r = float(input("Enter Rate: "))
t = float(input("Enter Time: "))
si = (p * r * t) / 100
print("Simple Interest =", si)

# Temperature Conversion
print("\n----- Temperature Conversion -----")
c = float(input("Enter Celsius: "))
f = (9 / 5) * c + 32
print("Fahrenheit =", f)

# Swap Numbers
print("\n----- Swap Two Numbers -----")
x = int(input("Enter x: "))
y = int(input("Enter y: "))
temp = x
x = y
y = temp
print("After Swapping")
print("x =", x)
print("y =", y)

# Marks
print("\n----- Student Marks -----")
s1 = int(input("Subject 1: "))
s2 = int(input("Subject 2: "))
s3 = int(input("Subject 3: "))
s4 = int(input("Subject 4: "))
s5 = int(input("Subject 5: "))
s6 = int(input("Subject 6: "))

total = s1 + s2 + s3 + s4 + s5 + s6
percentage = total / 6

print("Total Marks =", total)
print("Percentage =", percentage)

if s1 > 35 and s2 > 35 and s3 > 35 and s4 > 35 and s5 > 35 and s6 > 35:
    print("Result = PASS")
else:
    print("Result = FAIL")

print("\nProgram Completed Successfully")