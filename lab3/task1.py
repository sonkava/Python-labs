import random

# Введення розміру списку
n = int(input("Введіть кількість елементів n: "))

# Заповнення списку цілими числами від -10 до 10 (варіант б)
original_list = [random.randint(-10, 10) for i in range(n)]
print(f"\nОригінальний список: {original_list}")

# Формування нового списку: спочатку від'ємні, потім інші
negative = [x for x in original_list if x < 0]
non_negative = [x for x in original_list if x >= 0]
new_list = negative + non_negative

print(f"Новий список: {new_list}")
print(f"Від'ємні елементи: {negative}")
print(f"Невід'ємні елементи: {non_negative}")
