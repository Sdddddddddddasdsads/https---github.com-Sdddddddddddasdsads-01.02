import unittest
import sys

# Импортируем тесты из test_api.py
from test_api import TestJSONPlaceholderAPI

if __name__ == '__main__':
    print("=" * 60)
    print("ЗАПУСК 30 UNIT-ТЕСТОВ ДЛЯ JSONPLACEHOLDER API")
    print("=" * 60)
    print()
    
    # Создаем тестовый набор
    suite = unittest.TestSuite()
    
    # Добавляем все тесты из класса
    suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestJSONPlaceholderAPI))
    
    # Запускаем тесты
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("\n" + "=" * 60)
    print("ИТОГИ:")
    print(f"Всего тестов: {result.testsRun}")
    print(f"Успешно: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Провалено: {len(result.failures)}")
    print(f"Ошибок: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("✓ ВСЕ ТЕСТЫ ПРОЙДЕНЫ!")
    else:
        print("✗ ЕСТЬ ПРОБЛЕМЫ")
    print("=" * 60)
    
    # Завершаем с кодом ошибки если есть проблемы
    sys.exit(0 if result.wasSuccessful() else 1)