import os
import glob

class StudentFileManager:    
    def __init__(self, filename="students.txt"):
        """Ініціалізація менеджера"""
        self.filename = filename
    
    def create_file(self, students_data):
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                for name, grade in students_data:
                    f.write(f"{name}:{grade}\n")
            print(f"Файл '{self.filename}' створено та заповнено")
        except Exception as e:
            print(f"Помилка створення файлу: {e}")
    
    def read_file(self):
        students = []
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line:
                        parts = line.split(':')
                        if len(parts) == 2:
                            name = parts[0]
                            grade = float(parts[1])
                            students.append((name, grade))
            return students
        except FileNotFoundError:
            print(f"Файл '{self.filename}' не знайдено")
            return []
        except Exception as e:
            print(f"Помилка читання файлу: {e}")
            return []
    
    def append_to_file(self, students_data):
        try:
            with open(self.filename, 'a', encoding='utf-8') as f:
                for name, grade in students_data:
                    f.write(f"{name}:{grade}\n")
            print(f"Дані додано до файлу '{self.filename}'")
        except Exception as e:
            print(f"Помилка дозапису: {e}")
    
    def display_students(self):
        """Виводить список студентів на екран"""
        students = self.read_file()
        if not students:
            print("Файл порожній або не існує")
            return
        
        print(f"\n{'='*50}")
        print(f"СПИСОК СТУДЕНТІВ ({self.filename})")
        print(f"{'='*50}")
        print(f"{'№':<5}{'Ім\'я':<30}{'Середній бал':<15}")
        print(f"{'-'*50}")
        for i, (name, grade) in enumerate(students, 1):
            print(f"{i:<5}{name:<30}{grade:<15.2f}")
        print(f"{'='*50}")
        print(f"Всього студентів: {len(students)}")
    
    def search_by_name(self, search_name):
        students = self.read_file()
        results = [(name, grade) for name, grade in students 
                   if search_name.lower() in name.lower()]
        return results
    
    def search_by_grade(self, min_grade, max_grade):
        students = self.read_file()
        results = [(name, grade) for name, grade in students 
                   if min_grade <= grade <= max_grade]
        return results
    
    def sort_by_grade(self, reverse=False):
        students = self.read_file()
        if not students:
            print("Немає даних для сортування")
            return
        
        students.sort(key=lambda x: x[1], reverse=reverse)
        
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                for name, grade in students:
                    f.write(f"{name}:{grade}\n")
            order = "спаданням" if reverse else "зростанням"
            print(f"Файл відсортовано за {order} середнього балу")
        except Exception as e:
            print(f"Помилка сортування: {e}")

def find_student_files(directory=".", pattern="students*.txt"):
    search_path = os.path.join(directory, pattern)
    files = glob.glob(search_path)
    return files

def main():
    manager = StudentFileManager("students.txt")
    
    print("\n1. СТВОРЕННЯ ФАЙЛУ ТА ЗАПИС ДАНИХ")
    print("-"*60)
    initial_students = [
        ("Іван Петренко", 85.5),
        ("Марія Коваленко", 92.3),
        ("Олександр Сидоренко", 78.9),
        ("Анна Шевченко", 88.7),
        ("Дмитро Мельник", 95.2)
    ]
    manager.create_file(initial_students)
    
    print("\n2. ЧИТАННЯ ТА ВИВЕДЕННЯ ДАНИХ")
    print("-"*60)
    manager.display_students()
    
    print("\n3. ДОЗАПИС НОВИХ СТУДЕНТІВ")
    print("-"*60)
    new_students = [
        ("Олена Бондаренко", 91.5),
        ("Сергій Ткаченко", 82.4)
    ]
    manager.append_to_file(new_students)
    manager.display_students()
    
    print("\n4. ПОШУК ЗА ІМ'ЯМ")
    print("-"*60)
    search_name = "Олен"
    results = manager.search_by_name(search_name)
    print(f"Пошук '{search_name}':")
    if results:
        for name, grade in results:
            print(f"{name}: {grade}")
    else:
        print("Нічого не знайдено")
    
    print("\n5. ПОШУК ЗА ДІАПАЗОНОМ БАЛІВ (85-95)")
    print("-"*60)
    results = manager.search_by_grade(85, 95)
    print(f"Студенти з балами від 85 до 95:")
    for name, grade in results:
        print(f"{name}: {grade}")
    
    print("\n6. СОРТУВАННЯ ЗА СПАДАННЯМ БАЛУ")
    print("-"*60)
    manager.sort_by_grade(reverse=True)
    manager.display_students()

if __name__ == "__main__":
    main()
