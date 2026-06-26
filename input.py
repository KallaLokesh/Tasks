

print("===== Python Input and Output Errors =====\n")

# 1. Error: input without ()
print("1. Error: Using input without parentheses")
try:
    name = input      # Wrong
    print(name)
except Exception as e:
    print("Error:", e)

print("Correct Code:")
name = input("Enter your name: ")
print("Name:", name)
print()

# 2. Error: Printing variable name as a string
print("2. Error: Printing variable name as a string")
city = "Hyderabad"

print("Wrong Output:")
print("city")

print("Correct Output:")
print(city)
print()

# 3. Error: Adding integer to string
print("3. Error: Adding integer to string")
try:
    age = input("Enter your age: ")
    print(age + 5)
except Exception as e:
    print("Error:", e)

print("Correct Code:")
age = int(input("Enter your age again: "))
print("Age after 5 years:", age + 5)
print()

# 4. Error: Invalid integer input
print("4. Error: Invalid Integer Input")
try:
    number = int(input("Enter a number: "))
    print("You entered:", number)
except ValueError:
    print("Error: Please enter only numbers.")
print()

# 5. Error: String and integer concatenation
print("5. Error: Concatenating string and integer")
marks = 95

try:
    print("Marks: " + marks)
except Exception as e:
    print("Error:", e)

print("Correct Output:")
print("Marks:", marks)
print("Marks: " + str(marks))
print()

print("===== Program Completed Successfully =====")