text = input("Введіть текст: ")
vowels = {'a', 'e', 'i', 'o', 'u', 'y'}

found_vowels = set()

for char in text.lower():
    if char in vowels:
        found_vowels.add(char)

if found_vowels:
    sorted_vowels = sorted(found_vowels)
    print(f"\nГолосні літери в тексті (в алфавітному порядку): {sorted_vowels}")
    print(f"Або як рядок: {', '.join(sorted_vowels)}")
else:
    print("\nУ тексті немає голосних літер")
