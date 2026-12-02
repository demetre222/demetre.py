import random

random_numbers = [random.randint(-50, 50) for _ in range(20)]
even_numbers = [num for num in random_numbers if num % 2 == 0]

print("20 შემთხვევითი რიცხვის სია:", random_numbers)
print("მხოლოდ ლუწი რიცხვების სია:", even_numbers)