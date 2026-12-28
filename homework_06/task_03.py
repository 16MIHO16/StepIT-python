import random

numbers = []
even_numbers = []

for i in range(20):
    numbers.append(random.randint(-50, 50))

for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

print("All numbers:", numbers)
print("Even numbers:", even_numbers)
