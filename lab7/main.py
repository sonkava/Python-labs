class HomeLibrary:
    """Клас для управління домашньою бібліотекою"""
    
    def __init__(self):
        """Ініціалізація порожньої бібліотеки"""
        self.books = {}
        self.next_id = 1
    
    def add_book(self, author, title, publisher, genre, year):
        book_info = {
            'автор': author,
            'назва': title,
            'видавництво': publisher,
            'жанр': genre,
            'рік': year
        }
        book_id = self.next_id
        self.books[book_id] = book_info
        self.next_id += 1
        print(f"Книгу '{title}' додано з номером {book_id}")
        return book_id
    
    def remove_book(self, book_id):
        if book_id in self.books:
            title = self.books[book_id]['назва']
            del self.books[book_id]
            print(f"Книгу '{title}' (№{book_id}) видалено")
            return True
        else:
            print(f"Книга з номером {book_id} не знайдена")
            return False
    
    def get_book(self, book_id):
        return self.books.get(book_id, None)
    
    def search_by_author(self, author):
        results = {}
        for book_id, book_info in self.books.items():
            if author.lower() in book_info['автор'].lower():
                results[book_id] = book_info
        return results
    
    def search_by_year(self, year):
        results = {}
        for book_id, book_info in self.books.items():
            if book_info['рік'] == year:
                results[book_id] = book_info
        return results
    
    def search_by_genre(self, genre):
        results = {}
        for book_id, book_info in self.books.items():
            if genre.lower() in book_info['жанр'].lower():
                results[book_id] = book_info
        return results
    
    def search_by_publisher(self, publisher):
        results = {}
        for book_id, book_info in self.books.items():
            if publisher.lower() in book_info['видавництво'].lower():
                results[book_id] = book_info
        return results
    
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
    print("ДЕМОНСТРАЦІЯ КЛАСУ 'ДОМАШНЯ БІБЛІОТЕКА'")
    print("="*60)
    
    # Створення бібліотеки
    library = HomeLibrary()
    
    print("\n1. ДОДАВАННЯ КНИГ ДО БІБЛІОТЕКИ")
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
    
    print("\n3. ДОСТУП ДО КНИГИ ЗА НОМЕРОМ")
    print("-"*60)
    library.display_book(3)
    
    print("\n4. ПОШУК ЗА АВТОРОМ")
    print("-"*60)
    results = library.search_by_author("Тарас Шевченко")
    library.display_search_results(results, "автор: Тарас Шевченко")
    
    print("\n5. ПОШУК ЗА ЖАНРОМ")
    print("-"*60)
    results = library.search_by_genre("Поезія")
    library.display_search_results(results, "жанр: Поезія")
    
    print("\n6. ПОШУК ЗА РОКОМ ВИДАННЯ")
    print("-"*60)
    results = library.search_by_year(2015)
    library.display_search_results(results, "рік: 2015")
    
    print("\n7. ПОШУК ЗА ВИДАВНИЦТВОМ")
    print("-"*60)
    results = library.search_by_publisher("Веселка")
    library.display_search_results(results, "видавництво: Веселка")
    
    print("\n8. ВИДАЛЕННЯ КНИГИ")
    print("-"*60)
    library.remove_book(2)
    
    print("\n9. ВИВЕДЕННЯ БІБЛІОТЕКИ ПІСЛЯ ВИДАЛЕННЯ")
    print("-"*60)
    library.display_all()
    
    print("\n10. СПРОБА ДОСТУПУ ДО ВИДАЛЕНОЇ КНИГИ")
    print("-"*60)
    library.display_book(2)
    
    print("\n" + "="*60)
    print("ДЕМОНСТРАЦІЯ ЗАВЕРШЕНА")
    print("="*60)

if __name__ == "__main__":
    main()
