"""
Модуль для управления читателями библиотеки
"""

class Reader:
    """Класс для представления читателя библиотеки"""
    
    MAX_BOOKS = 5  # максимальное количество книг у читателя
    
    def __init__(self, name, reader_id, phone=""):
        self.name = name
        self.reader_id = reader_id
        self.phone = phone
        self.borrowed_books = []
        self.history = []
    
    def borrow_book(self, book_title):
        """Читатель берёт книгу"""
        if len(self.borrowed_books) >= self.MAX_BOOKS:
            return f"Ошибка: {self.name} уже взял максимальное количество книг ({self.MAX_BOOKS})"
        self.borrowed_books.append(book_title)
        self.history.append(f"Взял: {book_title}")
        return f"Читатель {self.name} взял книгу '{book_title}'"
    
    def return_book(self, book_title):
        """Читатель возвращает книгу"""
        if book_title in self.borrowed_books:
            self.borrowed_books.remove(book_title)
            self.history.append(f"Вернул: {book_title}")
            return f"Читатель {self.name} вернул книгу '{book_title}'"
        return f"Ошибка: Книга '{book_title}' не найдена у читателя {self.name}"
    
    def get_borrowed_books(self):
        """Показать все взятые книги"""
        if not self.borrowed_books:
            return f"{self.name} не взял ни одной книги"
        return f"{self.name} взял: {', '.join(self.borrowed_books)}"
    
    def get_history(self):
        """Показать историю операций"""
        if not self.history:
            return "История пуста"
        return "\n".join(self.history)


class ReaderManager:
    """Класс для управления всеми читателями"""
    
    def __init__(self):
        self.readers = {}
    
    def add_reader(self, reader):
        """Добавить читателя"""
        self.readers[reader.reader_id] = reader
        return f"Читатель {reader.name} добавлен (ID: {reader.reader_id})"
    
    def find_reader(self, reader_id):
        """Найти читателя по ID"""
        return self.readers.get(reader_id)
    
    def remove_reader(self, reader_id):
        """Удалить читателя"""
        if reader_id in self.readers:
            reader_name = self.readers[reader_id].name
            del self.readers[reader_id]
            return f"Читатель {reader_name} удалён"
        return "Читатель не найден"
    
    def update_reader(self, reader_id, name=None, phone=None):
        """Обновить данные читателя"""
        reader = self.find_reader(reader_id)
        if reader:
            if name:
                reader.name = name
            if phone:
                reader.phone = phone
            return f"Данные читателя {reader_id} обновлены"
        return "Читатель не найден"
    
    def list_all_readers(self):
        """Показать всех читателей"""
        if not self.readers:
            return "Список читателей пуст"
        
        result = "Список читателей:\n"
        for reader in self.readers.values():
            result += f"- ID: {reader.reader_id}, Имя: {reader.name}, Телефон: {reader.phone or 'не указан'}\n"
        return result
