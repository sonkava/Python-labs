import sqlite3

class HomeLibrary:
    """Клас для управління домашньою бібліотекою з підтримкою SQL бази даних"""
    
    def __init__(self, db_name="library.db"):
        self.db_name = db_name
        self.books = {}
        self.next_id = 1
        self._create_database()
        self._load_from_database()
    
    def _create_database(self):
        """Створює таблицю в базі даних, якщо вона не існує"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY,
                    author TEXT NOT NULL,
                    title TEXT NOT NULL,
                    publisher TEXT NOT NULL,
                    genre TEXT NOT NULL,
                    year INTEGER NOT NULL
                )
            ''')
            
            conn.commit()
            conn.close()
            print(f"База даних '{self.db_name}' готова до роботи")
        except sqlite3.Error as e:
            print(f"Помилка створення бази даних: {e}")
    
    def _load_from_database(self):
        """Завантажує дані з бази даних у пам'ять"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('SELECT id, author, title, publisher, genre, year FROM books')
            rows = cursor.fetchall()
            
            self.books = {}
            for row in rows:
                book_id, author, title, publisher, genre, year = row
                self.books[book_id] = {
                    'автор': author,
                    'назва': title,
                    'видавництво': publisher,
                    'жанр': genre,
                    'рік': year
                }
                if book_id >= self.next_id:
                    self.next_id = book_id + 1
            
            conn.close()
            print(f"Завантажено {len(self.books)} книг з бази даних")
        except sqlite3.Error as e:
            print(f"Помилка завантаження з бази даних: {e}")
    
    def add_book(self, author, title, publisher, genre, year):
        book_info = {
            'автор': author,
            'назва': title,
            'видавництво': publisher,
            'жанр': genre,
            'рік': year
        }
        
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO books (author, title, publisher, genre, year)
                VALUES (?, ?, ?, ?, ?)
            ''', (author, title, publisher, genre, year))
            
            book_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            self.books[book_id] = book_info
            if book_id >= self.next_id:
                self.next_id = book_id + 1
            
            print(f"Книгу '{title}' додано з номером {book_id}")
            return book_id
        except sqlite3.Error as e:
            print(f"Помилка додавання книги до БД: {e}")
            return None
    
    def remove_book(self, book_id):
        if book_id in self.books:
            title = self.books[book_id]['назва']
            
            try:
                conn = sqlite3.connect(self.db_name)
                cursor = conn.cursor()
                
                cursor.execute('DELETE FROM books WHERE id = ?', (book_id,))
                conn.commit()
                conn.close()
                
                del self.books[book_id]
                print(f"Книгу '{title}' (№{book_id}) видалено з бібліотеки та БД")
                return True
            except sqlite3.Error as e:
                print(f"Помилка видалення з БД: {e}")
                return False
        else:
            print(f"Книга з номером {book_id} не знайдена")
            return False
    
    def get_book(self, book_id):
        return self.books.get(book_id, None)
    
    def search_by_author(self, author):
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, author, title, publisher, genre, year 
                FROM books 
                WHERE author LIKE ?
            ''', (f'%{author}%',))
            
            rows = cursor.fetchall()
            conn.close()
            
            results = {}
            for row in rows:
                book_id, author, title, publisher, genre, year = row
                results[book_id] = {
                    'автор': author,
                    'назва': title,
                    'видавництво': publisher,
                    'жанр': genre,
                    'рік': year
                }
            return results
        except sqlite3.Error as e:
            print(f"Помилка пошуку в БД: {e}")
            return {}
    
    def search_by_year(self, year):
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, author, title, publisher, genre, year 
                FROM books 
                WHERE year = ?
            ''', (year,))
            
            rows = cursor.fetchall()
            conn.close()
            
            results = {}
            for row in rows:
                book_id, author, title, publisher, genre, year = row
                results[book_id] = {
                    'автор': author,
                    'назва': title,
                    'видавництво': publisher,
                    'жанр': genre,
                    'рік': year
                }
            return results
        except sqlite3.Error as e:
            print(f"Помилка пошуку в БД: {e}")
            return {}
    
    def search_by_genre(self, genre):
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, author, title, publisher, genre, year 
                FROM books 
                WHERE genre LIKE ?
            ''', (f'%{genre}%',))
            
            rows = cursor.fetchall()
            conn.close()
            
            results = {}
            for row in rows:
                book_id, author, title, publisher, genre, year = row
                results[book_id] = {
                    'автор': author,
                    'назва': title,
                    'видавництво': publisher,
                    'жанр': genre,
                    'рік': year
                }
            return results
        except sqlite3.Error as e:
            print(f"Помилка пошуку в БД: {e}")
            return {}
    
    def search_by_publisher(self, publisher):
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, author, title, publisher, genre, year 
                FROM books 
                WHERE publisher LIKE ?
            ''', (f'%{publisher}%',))
            
            rows = cursor.fetchall()
            conn.close()
            
            results = {}
            for row in rows:
                book_id, author, title, publisher, genre, year = row
                results[book_id] = {
                    'автор': author,
                    'назва': title,
                    'видавництво': publisher,
                    'жанр': genre,
                    'рік': year
                }
            return results
        except sqlite3.Error as e:
            print(f"Помилка пошуку в БД: {e}")
            return {}
    
    def search_by_title(self, title):
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, author, title, publisher, genre, year 
                FROM books 
                WHERE title LIKE ?
            ''', (f'%{title}%',))
            
            rows = cursor.fetchall()
            conn.close()
            
            results = {}
            for row in rows:
                book_id, author, title, publisher, genre, year = row
                results[book_id] = {
                    'автор': author,
                    'назва': title,
                    'видавництво': publisher,
                    'жанр': genre,
                    'рік': year
                }
            return results
        except sqlite3.Error as e:
            print(f"Помилка пошуку в БД: {e}")
            return {}
    
    def update_book(self, book_id, author=None, title=None, publisher=None, genre=None, year=None):
        if book_id not in self.books:
            print(f"✗ Книга з номером {book_id} не знайдена")
            return False
        
        book = self.books[book_id]
        
        # Використовуємо старі значення, якщо нові не задані
        new_author = author if author is not None else book['автор']
        new_title = title if title is not None else book['назва']
        new_publisher = publisher if publisher is not None else book['видавництво']
        new_genre = genre if genre is not None else book['жанр']
        new_year = year if year is not None else book['рік']
        
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE books 
                SET author = ?, title = ?, publisher = ?, genre = ?, year = ?
                WHERE id = ?
            ''', (new_author, new_title, new_publisher, new_genre, new_year, book_id))
            
            conn.commit()
            conn.close()
            
            # Оновлюємо в пам'яті
            self.books[book_id] = {
                'автор': new_author,
                'назва': new_title,
                'видавництво': new_publisher,
                'жанр': new_genre,
                'рік': new_year
            }
            
            print(f"Книгу №{book_id} оновлено")
            return True
        except sqlite3.Error as e:
            print(f"Помилка оновлення в БД: {e}")
            return False
    
    def clear_database(self):
        """Видаляє всі записи з бази даних"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM books')
            conn.commit()
            conn.close()
            
            self.books = {}
            self.next_id = 1
            
            print("База даних очищена")
            return True
        except sqlite3.Error as e:
            print(f"Помилка очищення БД: {e}")
            return False
    
    def display_book(self, book_id):
        """Виводить інформацію про книгу за номером"""
        book = self.get_book(book_id)
        if book:
            print(f"\n{'='*50}")
            print(f"Книга №{book_id}")
            print(f"{'='*50}")
            for key, value in book.items():
                print(f"{key.capitalize():15}: {value}")
            print(f"{'='*50}")
        else:
            print(f"Книга №{book_id} не знайдена")
    
    def display_all(self):
        """Виводить інформацію про всі книги"""
        if not self.books:
            print("Бібліотека порожня")
            return
        
        print(f"\n{'='*50}")
        print(f"ВСІ КНИГИ В БІБЛІОТЕЦІ (всього: {len(self.books)})")
        print(f"{'='*50}")
        for book_id, book_info in sorted(self.books.items()):
            print(f"\nКнига №{book_id}:")
            print(f"  Автор: {book_info['автор']}")
            print(f"  Назва: {book_info['назва']}")
            print(f"  Видавництво: {book_info['видавництво']}")
            print(f"  Жанр: {book_info['жанр']}")
            print(f"  Рік: {book_info['рік']}")
    
    def display_search_results(self, results, search_type):
        """Виводить результати пошуку"""
        if not results:
            print(f"За критерієм '{search_type}' нічого не знайдено")
            return
        
        print(f"\n{'='*50}")
        print(f"Знайдено книг: {len(results)}")
        print(f"{'='*50}")
        for book_id, book_info in results.items():
            print(f"\nКнига №{book_id}:")
            print(f"  Автор: {book_info['автор']}")
            print(f"  Назва: {book_info['назва']}")
            print(f"  Видавництво: {book_info['видавництво']}")
            print(f"  Жанр: {book_info['жанр']}")
            print(f"  Рік: {book_info['рік']}")

def main():
    print("="*60)
    print("ДЕМОНСТРАЦІЯ КЛАСУ 'ДОМАШНЯ БІБЛІОТЕКА' З SQL")
    print("="*60)
    
    # Створення бібліотеки
    library = HomeLibrary("library.db")
    
    print("\n1. ДОДАВАННЯ КНИГ ДО БІБЛІОТЕКИ (запис у БД)")
    print("-"*60)
    library.add_book("Тарас Шевченко", "Кобзар", "А-БА-БА-ГА-ЛА-МА-ГА", "Поезія", 2014)
    library.add_book("Іван Франко", "Захар Беркут", "Веселка", "Історичний роман", 1990)
    library.add_book("Ліна Костенко", "Маруся Чурай", "Либідь", "Поезія", 1979)
    library.add_book("Михайло Коцюбинський", "Тіні забутих предків", "Знання", "Повість", 1988)
    library.add_book("Тарас Шевченко", "Гайдамаки", "Освіта", "Поезія", 2010)
    library.add_book("Пауло Коельо", "Алхімік", "КСД", "Філософська проза", 2015)
    
    print("\n2. ВИВЕДЕННЯ ВСІХ КНИГ")
    print("-"*60)
    library.display_all()
    
    print("\n3. ПОШУК ЗА АВТОРОМ (з БД)")
    print("-"*60)
    results = library.search_by_author("Тарас Шевченко")
    library.display_search_results(results, "автор: Тарас Шевченко")
    
    print("\n4. ПОШУК ЗА ЖАНРОМ (з БД)")
    print("-"*60)
    results = library.search_by_genre("Поезія")
    library.display_search_results(results, "жанр: Поезія")
    
    print("\n5. ПОШУК ЗА РОКОМ ВИДАННЯ (з БД)")
    print("-"*60)
    results = library.search_by_year(2015)
    library.display_search_results(results, "рік: 2015")
    
    print("\n6. ПОШУК ЗА НАЗВОЮ (з БД)")
    print("-"*60)
    results = library.search_by_title("Алхімік")
    library.display_search_results(results, "назва: Алхімік")
    
    print("\n7. ОНОВЛЕННЯ КНИГИ")
    print("-"*60)
    library.update_book(6, year=2020)
    library.display_book(6)
    
    print("\n8. ВИДАЛЕННЯ КНИГИ (з БД)")
    print("-"*60)
    library.remove_book(2)
    
    print("\n9. ВИВЕДЕННЯ ПІСЛЯ ВИДАЛЕННЯ")
    print("-"*60)
    library.display_all()
    
    print("\n10. ПЕРЕВІРКА ЗБЕРЕЖЕННЯ В БД")
    print("-"*60)
    print("Створюємо новий екземпляр бібліотеки (перезавантаження з БД)...")
    library2 = HomeLibrary("library.db")
    library2.display_all()
    
    print("\n" + "="*60)
    print("ДЕМОНСТРАЦІЯ ЗАВЕРШЕНА")
    print("="*60)
    print("\nСтворено файл бази даних: library.db")

if __name__ == "__main__":
    main()
