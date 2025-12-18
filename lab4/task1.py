sentence = input("Введіть речення: ")
words = sentence.split()

# а) слова, які розпочинаються і закінчуються на одну літеру
print("\nа) Слова, що починаються і закінчуються на одну літеру:")
for word in words:
    clean_word = word.strip('.,!?;:')
    if len(clean_word) > 0 and clean_word[0].lower() == clean_word[-1].lower():
        print(f"  - {word}")

# б) слова, які містять три літери "е"
print("\nб) Слова, що містять три літери 'е':")
for word in words:
    if word.lower().count('е') == 3:
        print(f"  - {word}")

# в) слова, які містять хоча б одну літеру "о"
print("\nв) Слова, що містять хоча б одну літеру 'о':")
for word in words:
    if 'о' in word.lower():
        print(f"  - {word}")

print("\n" + "=" * 60)
