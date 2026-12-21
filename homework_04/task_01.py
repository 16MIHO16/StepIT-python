weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (m): "))

bmi = weight / height ** 2

print("BMI:", bmi)

if bmi < 19:
    print("Underweight")
elif bmi <= 25:
    print("Normalweight")
else:
    print("Overweight")
