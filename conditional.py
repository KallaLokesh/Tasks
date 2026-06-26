

num = int(input("Enter a number: "))

if num > 0:
    print("The number is Positive")
else:
    print("The number is Not Positive")


# 2. Check whether the given character is uppercase or lowercase
# (Without using built-in functions)

ch = input("\nEnter a character: ")

if ch >= 'A' and ch <= 'Z':
    print("Uppercase Letter")
elif ch >= 'a' and ch <= 'z':
    print("Lowercase Letter")
else:
    print("Not an Alphabet")


# 3. Check Pass or Fail (6 Subjects)

print("\nEnter Marks for 6 Subjects")

s1 = int(input("Subject 1: "))
s2 = int(input("Subject 2: "))
s3 = int(input("Subject 3: "))
s4 = int(input("Subject 4: "))
s5 = int(input("Subject 5: "))
s6 = int(input("Subject 6: "))

if s1 > 35 and s2 > 35 and s3 > 35 and s4 > 35 and s5 > 35 and s6 > 35:
    print("Result: Pass")
else:
    print("Result: Fail")