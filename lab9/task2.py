def count_characters(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        total_chars = len(content)
        without_spaces = len(content.replace(' ', '').replace('\n', '').replace('\t', ''))
        letters = sum(1 for c in content if c.isalpha())
        digits = sum(1 for c in content if c.isdigit())
        spaces = content.count(' ')
        newlines = content.count('\n')
        
        return {
            'total': total_chars,
            'without_spaces': without_spaces,
            'letters': letters,
            'digits': digits,
            'spaces': spaces,
            'newlines': newlines
        }
    except FileNotFoundError:
        print(f"Файл '{filename}' не знайдено")
        return None
    except Exception as e:
        print(f"Помилка читання файлу: {e}")
        return None

def display_character_stats(filename):
    """Виводить статистику символів у файлі"""
    stats = count_characters(filename)
    if stats:
        print(f"\n{'='*50}")
        print(f"СТАТИСТИКА СИМВОЛІВ: {filename}")
        print(f"{'='*50}")
        print(f"Всього символів (з пробілами):    {stats['total']}")
        print(f"Символів (без пробілів):          {stats['without_spaces']}")
        print(f"Літер:                            {stats['letters']}")
        print(f"Цифр:                             {stats['digits']}")
        print(f"Пробілів:                         {stats['spaces']}")
        print(f"Переносів рядка:                  {stats['newlines']}")
        print(f"{'='*50}")

def main():
    print("\n1. СТВОРЕННЯ ТЕСТОВОГО ФАЙЛУ")
    print("-"*60)
    test_filename = "test_text.txt"
    test_content = """Це тестовий текст для підрахунку символів.
У ньому є літери, цифри 123, пробіли та розділові знаки!
Загалом цей файл містить декілька рядків тексту.
Python - це чудова мова програмування."""
    
    try:
        with open(test_filename, 'w', encoding='utf-8') as f:
            f.write(test_content)
        print(f"Файл '{test_filename}' створено")
    except Exception as e:
        print(f"Помилка: {e}")
    
    print("\n3. ПІДРАХУНОК СИМВОЛІВ У ФАЙЛІ СТУДЕНТІВ")
    print("-"*60)
    display_character_stats("students.txt")
    
    print("\n" + "="*60)
    print("ДЕМОНСТРАЦІЯ ЗАВЕРШЕНА")
    print("="*60)

if __name__ == "__main__":
    main()
