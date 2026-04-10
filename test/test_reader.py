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

def test_return_book():
    """Тест возврата книги"""
    reader = Reader("Алексей Иванов", "R003")
    reader.borrow_book("Преступление и наказание")
    result = reader.return_book("Преступление и наказание")
    assert "Преступление и наказание" not in reader.borrowed_books
    assert "Вернул" in result
    print("✓ Тест возврата книги пройден")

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
    test_return_book()
    test_reader_manager()
    test_list_readers()
    print("\n✅ Все тесты для модуля Reader пройдены успешно!")
