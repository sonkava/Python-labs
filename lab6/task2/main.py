from list_operations import (
    sort_list,
    search_element,
    search_sequence,
    find_five_min,
    find_five_max,
    calculate_average,
    remove_duplicates
)

print("=" * 60)
print("ДЕМОНСТРАЦІЯ РОБОТИ МОДУЛЯ list_operations")
print("=" * 60)

# Тестовий список
test_list = [15, 3, 45, 2, 67, 23, 89, 12, 5, 34, 3, 15]
print(f"\nТестовий список: {test_list}")

# 1. Сортування
print("\n1. СОРТУВАННЯ:")
print(f"   За зростанням: {sort_list(test_list)}")
print(f"   За спаданням: {sort_list(test_list, reverse=True)}")

# 2. Пошук елементу за значенням
print("\n2. ПОШУК ЕЛЕМЕНТУ ЗА ЗНАЧЕННЯМ:")
search_value = 45
index = search_element(test_list, search_value)
if index != -1:
    print(f"   Елемент {search_value} знайдено на позиції {index}")
else:
    print(f"   Елемент {search_value} не знайдено")

# 3. Пошук послідовності
print("\n3. ПОШУК ПОСЛІДОВНОСТІ:")
test_list2 = [1, 2, 3, 4, 5, 6, 7, 8]
sequence = [4, 5, 6]
print(f"   Список: {test_list2}")
print(f"   Шукаємо: {sequence}")
seq_index = search_sequence(test_list2, sequence)
if seq_index != -1:
    print(f"   Послідовність знайдено на позиції {seq_index}")
else:
    print(f"   Послідовність не знайдено")

# 4. П'ять мінімальних елементів
print("\n4. П'ЯТЬ МІНІМАЛЬНИХ ЕЛЕМЕНТІВ:")
print(f"   {find_five_min(test_list)}")

# 5. П'ять максимальних елементів
print("\n5. П'ЯТЬ МАКСИМАЛЬНИХ ЕЛЕМЕНТІВ:")
print(f"   {find_five_max(test_list)}")

# 6. Середнє арифметичне
print("\n6. СЕРЕДНЄ АРИФМЕТИЧНЕ:")
average = calculate_average(test_list)
print(f"   Середнє значення: {average:.2f}")

# 7. Видалення дублікатів
print("\n7. ВИДАЛЕННЯ ДУБЛІКАТІВ:")
print(f"   Початковий список: {test_list}")
unique_list = remove_duplicates(test_list)
print(f"   Без дублікатів: {unique_list}")

print("\n" + "=" * 60)
print("ІНТЕРАКТИВНИЙ РЕЖИМ")
print("=" * 60)

# Створення власного списку
user_input = input("\nВведіть числа через пробіл: ")
user_list = [int(x) for x in user_input.split()]

print(f"\nВаш список: {user_list}")
print(f"Відсортований: {sort_list(user_list)}")
print(f"Середнє: {calculate_average(user_list):.2f}")
print(f"Мін 5: {find_five_min(user_list)}")
print(f"Макс 5: {find_five_max(user_list)}")
print(f"Без дублікатів: {remove_duplicates(user_list)}")

print("\n" + "=" * 60)
