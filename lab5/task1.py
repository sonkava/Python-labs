import math

def find_average(lst):
    return sum(lst) / len(lst) if lst else 0

print("\nТестування функцій:\n")

lst3 = [15, 3, 45, 2, 67, 23, 89, 12, 5, 34]
print(f"Середнє арифметичне: {find_average(lst3):.2f}")

