import random

# Введення імені та прізвища
name = input("Введіть ім'я: ")
surname = input("Введіть прізвище: ")

n = len(name)  # кількість стовпців
m = len(surname)  # кількість рядків

print(f"\nРозмір матриці: {m} x {n}")

# Заповнення матриці дійсними числами від -10 до 10 (варіант г)
matrix = [[random.uniform(-10, 10) for j in range(n)] for i in range(m)]

print("\nМатриця:")
for row in matrix:
    print([f"{x:6.2f}" for x in row])

# Обчислення суми елементів кожного стовпця
column_sums = []
for j in range(n):
    col_sum = sum(matrix[i][j] for i in range(m))
    column_sums.append(col_sum)

print(f"\nСуми елементів у кожному стовпці: {[f'{x:.2f}' for x in column_sums]}")

# Виведення детально
print("\nДетально по стовпцях:")
for j in range(n):
    print(f"Стовпець {j + 1}: {column_sums[j]:.2f}")
