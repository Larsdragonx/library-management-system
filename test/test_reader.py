"""
Тесты для модуля управления читателями
"""

import sys
sys.path.append('src')

from reader import Reader, ReaderManager

def test_reader_creation():
    """Тест создания читателя"""
    reader = Reader("Иван Петров", "R001", "+7-999-123-45-67")
    assert reader.name == "Иван Петров"
    assert reader.reader_id == "R001"
    assert reader.phone == "+7-999-123-45-67"
    assert len(reader.borrowed_books) == 0
    print("✓ Тест создания читателя пройден")

def test_borrow_book():
    """Тест выдачи книги читателю"""
    reader = Reader("Мария Сидорова", "R002")
    result = reader.borrow_book("Война и мир")
    assert "Война и мир" in reader.borrowed_books
    assert "Взял" in result
    print("✓ Тест выдачи книги пройден")

def test_max_books_limit():
    """Тест ограничения на максимальное количество книг"""
    reader = Reader("Пётр Иванов", "R004")
    # Берём 5 книг (максимум)
    for i in range(5):
        reader.borrow_book(f"Книга {i}")
    
    # Пытаемся взять 6-ю книгу
    result = reader.borrow_book("6-я книга")
    assert "Ошибка" in result
    assert "максимальное количество" in result
    print("✓ Тест ограничения на 5 книг пройден")

def test_return_book():
    """Тест возврата книги"""
    reader = Reader("Алексей Иванов", "R003")
    reader.borrow_book("Преступление и наказание")
    result = reader.return_book("Преступление и наказание")
    assert "Преступление и наказание" not in reader.borrowed_books
    assert "Вернул" in result
    print("✓ Тест возврата книги пройден")

def test_return_unborrowed_book():
    """Тест возврата книги, которую не брали"""
    reader = Reader("Сергей Петров", "R005")
    result = reader.return_book("Несуществующая книга")
    assert "Ошибка" in result
    assert "не найдена" in result
    print("✓ Тест возврата чужой книги пройден")

def test_reader_manager():
    """Тест менеджера читателей"""
    manager = ReaderManager()
    reader = Reader("Тестовый Читатель", "R999")
    
    result = manager.add_reader(reader)
    assert "добавлен" in result
    assert len(manager.readers) == 1
    
    found = manager.find_reader("R999")
    assert found is not None
    assert found.name == "Тестовый Читатель"
    
    result = manager.remove_reader("R999")
    assert "удалён" in result
    assert len(manager.readers) == 0
    
    print("✓ Тест менеджера читателей пройден")

def test_update_reader():
    """Тест обновления данных читателя"""
    manager = ReaderManager()
    reader = Reader("Старое Имя", "U999", "111-111")
    manager.add_reader(reader)
    
    result = manager.update_reader("U999", name="Новое Имя", phone="222-222")
    assert "обновлены" in result
    
    updated = manager.find_reader("U999")
    assert updated.name == "Новое Имя"
    assert updated.phone == "222-222"
    print("✓ Тест обновления читателя пройден")

def test_list_readers():
    """Тест вывода списка читателей"""
    manager = ReaderManager()
    manager.add_reader(Reader("Пользователь 1", "U001"))
    manager.add_reader(Reader("Пользователь 2", "U002"))
    
    result = manager.list_all_readers()
    assert "Пользователь 1" in result
    assert "Пользователь 2" in result
    print("✓ Тест вывода списка пройден")

if __name__ == "__main__":
    test_reader_creation()
    test_borrow_book()
    test_max_books_limit()
    test_return_book()
    test_return_unborrowed_book()
    test_reader_manager()
    test_update_reader()
    test_list_readers()
    print("\n✅ Все тесты для модуля Reader пройдены успешно!")
