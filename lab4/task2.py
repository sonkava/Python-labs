text = input("Введіть текст: ")
vowels = {'a', 'e', 'i', 'o', 'u', 'y'}

vowel_count = 0
consonant_count = 0

for char in text.lower():
    if char.isalpha():
        if char in vowels:
            vowel_count += 1
        else:
            consonant_count += 1

print(f"\nГолосних літер: {vowel_count}")
print(f"Приголосних літер: {consonant_count}")

if vowel_count > consonant_count:
    print("Результат: Голосних літер більше")
elif consonant_count > vowel_count:
    print("Результат: Приголосних літер більше")
else:
    print("Результат: Голосних і приголосних порівну")
