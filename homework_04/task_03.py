a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

if a == b or a == c or b == c:
    print("Enter different numbers")
elif a > b and a > c:
    print("Maximum:", a)
elif b > a and b > c:
    print("Maximum:", b)
else:
    print("Maximum:", c)
