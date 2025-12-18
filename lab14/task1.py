import matplotlib.pyplot as plt
from collections import Counter
import os

def read_text_from_file(filename):
    """Зчитування тексту з файлу"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Файл '{filename}' не знайдено. Створюємо тестовий файл...")
        # Створюємо тестовий файл з текстом
        test_text = """Це тестовий текст для аналізу частоти появи літер.
Програма рахує скільки разів кожна літера зустрічається у тексті.
Гістограма показує візуальне представлення цих даних.
Аналіз частоти літер корисний для криптографії та лінгвістики."""
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(test_text)
        print(f"Створено файл '{filename}' з тестовим текстом.")
        return test_text

def analyze_letter_frequency(text):
    """Аналіз частоти появи літер у тексті"""
    # Перетворюємо текст у нижній регістр і відбираємо тільки літери
    letters = [char.lower() for char in text if char.isalpha()]
    
    # Підраховуємо частоту кожної літери
    frequency = Counter(letters)
    
    return frequency

def plot_histogram(frequency, filename='letter_frequency_histogram.png'):
    """Побудова та збереження гістограми"""
    # Сортуємо літери за алфавітом
    sorted_letters = sorted(frequency.items())
    letters = [item[0] for item in sorted_letters]
    counts = [item[1] for item in sorted_letters]
    
    # Створення гістограми
    plt.figure(figsize=(14, 8))
    bars = plt.bar(letters, counts, color='steelblue', edgecolor='navy', alpha=0.7)
    
    # Додаємо значення над кожним стовпчиком
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom', fontsize=9)
    
    # Налаштування графіка
    plt.title('Гістограма частоти появи літер у тексті', 
              fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Літери', fontsize=14)
    plt.ylabel('Частота появи', fontsize=14)
    plt.grid(axis='y', linestyle='--', alpha=0.3)
    
    # Покращення відображення
    plt.xticks(rotation=0, fontsize=10)
    plt.tight_layout()
    
    # Збереження графіка
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"\nГістограму успішно збережено у файл '{filename}'")
    
    # Відображення графіка
    plt.show()

def print_statistics(frequency, text):
    """Виведення статистики"""
    total_letters = sum(frequency.values())
    unique_letters = len(frequency)
    
    print("\n" + "="*50)
    print("СТАТИСТИКА АНАЛІЗУ ТЕКСТУ")
    print("="*50)
    print(f"Загальна кількість символів у тексті: {len(text)}")
    print(f"Загальна кількість літер: {total_letters}")
    print(f"Унікальних літер: {unique_letters}")
    print("\nТоп-10 найпопулярніших літер:")
    print("-"*50)
    
    for i, (letter, count) in enumerate(frequency.most_common(10), 1):
        percentage = (count / total_letters) * 100
        print(f"{i:2d}. '{letter}' - {count:3d} разів ({percentage:5.2f}%)")
    print("="*50)

# Головна функція
def main():
    # Назва файлу для зчитування
    input_filename = 'text_for_analysis.txt'
    
    print("Програма аналізу частоти літер у тексті")
    print("-" * 50)
    
    # Зчитування тексту
    text = read_text_from_file(input_filename)
    print(f"Прочитано {len(text)} символів з файлу '{input_filename}'")
    
    # Аналіз частоти літер
    frequency = analyze_letter_frequency(text)
    
    # Виведення статистики
    print_statistics(frequency, text)
    
    # Побудова та збереження гістограми
    plot_histogram(frequency)
    
    print("\nАналіз завершено успішно!")

# Запуск програми
if __name__ == "__main__":
    main()
