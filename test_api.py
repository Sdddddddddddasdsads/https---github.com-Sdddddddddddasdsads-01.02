import unittest
import requests
import json

BASE_URL = "https://jsonplaceholder.typicode.com"

class TestJSONPlaceholderAPI(unittest.TestCase):
    
    def _print_result(self, test_name, status_code, message):
        """Вспомогательный метод для вывода результатов"""
        print(f"{test_name}:")
        print(f"  Статус код: {status_code}")
        print(f"  Сообщение: {message}")
        print("-" * 50)
    
    # 1. Проверка получения списка пользователей
    def test_get_all_users(self):
        test_name = "1. Получение списка пользователей"
        response = requests.get(f"{BASE_URL}/users")
        
        try:
            self.assertEqual(response.status_code, 200)
            users = response.json()
            self.assertIsInstance(users, list)
            self.assertEqual(len(users), 10)
            self.assertIn('id', users[0])
            self.assertIn('name', users[0])
            self.assertIn('email', users[0])
            self._print_result(test_name, response.status_code, "✓ Успешно. Получено 10 пользователей")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 2. Проверка получения одного пользователя
    def test_get_single_user(self):
        test_name = "2. Получение одного пользователя (ID=1)"
        response = requests.get(f"{BASE_URL}/users/1")
        
        try:
            self.assertEqual(response.status_code, 200)
            user = response.json()
            self.assertEqual(user['id'], 1)
            self.assertIn('name', user)
            self.assertIn('email', user)
            self._print_result(test_name, response.status_code, f"✓ Успешно. Пользователь: {user['name']}")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 3. Проверка получения несуществующего пользователя
    def test_get_nonexistent_user(self):
        test_name = "3. Получение несуществующего пользователя (ID=999)"
        response = requests.get(f"{BASE_URL}/users/999")
        
        try:
            self.assertEqual(response.status_code, 404)
            self._print_result(test_name, response.status_code, "✓ Успешно. Ресурс не найден (ожидаемо)")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 4. Проверка создания нового пользователя
    def test_create_user(self):
        test_name = "4. Создание нового пользователя"
        new_user = {
            "name": "Test User",
            "email": "test@example.com"
        }
        response = requests.post(f"{BASE_URL}/users", json=new_user)
        
        try:
            self.assertEqual(response.status_code, 201)
            created_user = response.json()
            self.assertIn('id', created_user)
            self.assertEqual(created_user['name'], new_user['name'])
            self.assertEqual(created_user['email'], new_user['email'])
            self._print_result(test_name, response.status_code, f"✓ Успешно. Создан пользователь с ID: {created_user['id']}")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 5. Проверка обновления пользователя
    def test_update_user(self):
        test_name = "5. Полное обновление пользователя (ID=1)"
        updated_data = {
            "name": "Updated Name",
            "email": "updated@example.com"
        }
        response = requests.put(f"{BASE_URL}/users/1", json=updated_data)
        
        try:
            self.assertEqual(response.status_code, 200)
            updated_user = response.json()
            self.assertEqual(updated_user['name'], updated_data['name'])
            self.assertEqual(updated_user['email'], updated_data['email'])
            self._print_result(test_name, response.status_code, f"✓ Успешно. Обновлен пользователь: {updated_user['name']}")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 6. Проверка частичного обновления пользователя
    def test_patch_user(self):
        test_name = "6. Частичное обновление пользователя (только email)"
        patch_data = {"email": "patched@example.com"}
        response = requests.patch(f"{BASE_URL}/users/1", json=patch_data)
        
        try:
            self.assertEqual(response.status_code, 200)
            patched_user = response.json()
            self.assertEqual(patched_user['email'], patch_data['email'])
            self._print_result(test_name, response.status_code, f"✓ Успешно. Email обновлен на: {patched_user['email']}")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 7. Проверка удаления пользователя
    def test_delete_user(self):
        test_name = "7. Удаление пользователя (ID=1)"
        response = requests.delete(f"{BASE_URL}/users/1")
        
        try:
            self.assertEqual(response.status_code, 200)
            self._print_result(test_name, response.status_code, "✓ Успешно. Пользователь удален")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 8. Проверка получения постов пользователя
    def test_get_user_posts(self):
        test_name = "8. Получение постов пользователя (ID=1)"
        response = requests.get(f"{BASE_URL}/users/1/posts")
        
        try:
            self.assertEqual(response.status_code, 200)
            posts = response.json()
            self.assertIsInstance(posts, list)
            for post in posts:
                self.assertEqual(post['userId'], 1)
            self._print_result(test_name, response.status_code, f"✓ Успешно. Получено {len(posts)} постов")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 9. Проверка получения списка постов
    def test_get_all_posts(self):
        test_name = "9. Получение всех постов"
        response = requests.get(f"{BASE_URL}/posts")
        
        try:
            self.assertEqual(response.status_code, 200)
            posts = response.json()
            self.assertIsInstance(posts, list)
            self.assertGreater(len(posts), 0)
            self.assertIn('id', posts[0])
            self.assertIn('title', posts[0])
            self.assertIn('body', posts[0])
            self._print_result(test_name, response.status_code, f"✓ Успешно. Получено {len(posts)} постов")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 10. Проверка получения одного поста
    def test_get_single_post(self):
        test_name = "10. Получение одного поста (ID=1)"
        response = requests.get(f"{BASE_URL}/posts/1")
        
        try:
            self.assertEqual(response.status_code, 200)
            post = response.json()
            self.assertEqual(post['id'], 1)
            self.assertIn('title', post)
            self.assertIn('body', post)
            self._print_result(test_name, response.status_code, f"✓ Успешно. Пост: {post['title'][:30]}...")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 11. Проверка создания нового поста
    def test_create_post(self):
        test_name = "11. Создание нового поста"
        new_post = {
            "title": "Test Post",
            "body": "Test content",
            "userId": 1
        }
        response = requests.post(f"{BASE_URL}/posts", json=new_post)
        
        try:
            self.assertEqual(response.status_code, 201)
            created_post = response.json()
            self.assertIn('id', created_post)
            self.assertEqual(created_post['title'], new_post['title'])
            self._print_result(test_name, response.status_code, f"✓ Успешно. Создан пост с ID: {created_post['id']}")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 12. Проверка обновления поста
    def test_update_post(self):
        test_name = "12. Обновление поста (ID=1)"
        updated_data = {
            "title": "Updated Title",
            "body": "Updated content",
            "userId": 1
        }
        response = requests.put(f"{BASE_URL}/posts/1", json=updated_data)
        
        try:
            self.assertEqual(response.status_code, 200)
            updated_post = response.json()
            self.assertEqual(updated_post['title'], updated_data['title'])
            self.assertEqual(updated_post['body'], updated_data['body'])
            self._print_result(test_name, response.status_code, "✓ Успешно. Пост обновлен")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 13. Проверка удаления поста
    def test_delete_post(self):
        test_name = "13. Удаление поста (ID=1)"
        response = requests.delete(f"{BASE_URL}/posts/1")
        
        try:
            self.assertEqual(response.status_code, 200)
            self._print_result(test_name, response.status_code, "✓ Успешно. Пост удален")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 14. Проверка получения комментариев к посту
    def test_get_post_comments(self):
        test_name = "14. Получение комментариев к посту (ID=1)"
        response = requests.get(f"{BASE_URL}/posts/1/comments")
        
        try:
            self.assertEqual(response.status_code, 200)
            comments = response.json()
            self.assertIsInstance(comments, list)
            for comment in comments:
                self.assertEqual(comment['postId'], 1)
            self._print_result(test_name, response.status_code, f"✓ Успешно. Получено {len(comments)} комментариев")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 15. Проверка получения списка комментариев
    def test_get_all_comments(self):
        test_name = "15. Получение всех комментариев"
        response = requests.get(f"{BASE_URL}/comments")
        
        try:
            self.assertEqual(response.status_code, 200)
            comments = response.json()
            self.assertIsInstance(comments, list)
            self.assertGreater(len(comments), 0)
            self.assertIn('id', comments[0])
            self.assertIn('postId', comments[0])
            self.assertIn('email', comments[0])
            self._print_result(test_name, response.status_code, f"✓ Успешно. Получено {len(comments)} комментариев")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 16. Проверка получения одного комментария
    def test_get_single_comment(self):
        test_name = "16. Получение одного комментария (ID=1)"
        response = requests.get(f"{BASE_URL}/comments/1")
        
        try:
            self.assertEqual(response.status_code, 200)
            comment = response.json()
            self.assertEqual(comment['id'], 1)
            self.assertIn('postId', comment)
            self.assertIn('email', comment)
            self._print_result(test_name, response.status_code, f"✓ Успешно. Комментарий от: {comment['email']}")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 17. Проверка создания нового комментария
    def test_create_comment(self):
        test_name = "17. Создание нового комментария"
        new_comment = {
            "postId": 1,
            "name": "Test Comment",
            "email": "test@example.com",
            "body": "Test comment content"
        }
        response = requests.post(f"{BASE_URL}/comments", json=new_comment)
        
        try:
            self.assertEqual(response.status_code, 201)
            created_comment = response.json()
            self.assertIn('id', created_comment)
            self.assertEqual(created_comment['name'], new_comment['name'])
            self._print_result(test_name, response.status_code, f"✓ Успешно. Создан комментарий с ID: {created_comment['id']}")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 18. Проверка получения альбомов пользователя
    def test_get_user_albums(self):
        test_name = "18. Получение альбомов пользователя (ID=1)"
        response = requests.get(f"{BASE_URL}/users/1/albums")
        
        try:
            self.assertEqual(response.status_code, 200)
            albums = response.json()
            self.assertIsInstance(albums, list)
            for album in albums:
                self.assertEqual(album['userId'], 1)
            self._print_result(test_name, response.status_code, f"✓ Успешно. Получено {len(albums)} альбомов")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 19. Проверка получения списка альбомов
    def test_get_all_albums(self):
        test_name = "19. Получение всех альбомов"
        response = requests.get(f"{BASE_URL}/albums")
        
        try:
            self.assertEqual(response.status_code, 200)
            albums = response.json()
            self.assertIsInstance(albums, list)
            self.assertEqual(len(albums), 100)
            self.assertIn('id', albums[0])
            self.assertIn('title', albums[0])
            self.assertIn('userId', albums[0])
            self._print_result(test_name, response.status_code, f"✓ Успешно. Получено {len(albums)} альбомов")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 20. Проверка получения одного альбома
    def test_get_single_album(self):
        test_name = "20. Получение одного альбома (ID=1)"
        response = requests.get(f"{BASE_URL}/albums/1")
        
        try:
            self.assertEqual(response.status_code, 200)
            album = response.json()
            self.assertEqual(album['id'], 1)
            self.assertIn('title', album)
            self.assertIn('userId', album)
            self._print_result(test_name, response.status_code, f"✓ Успешно. Альбом: {album['title'][:30]}...")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 21. Проверка получения фотографий альбома
    def test_get_album_photos(self):
        test_name = "21. Получение фотографий альбома (ID=1)"
        response = requests.get(f"{BASE_URL}/albums/1/photos")
        
        try:
            self.assertEqual(response.status_code, 200)
            photos = response.json()
            self.assertIsInstance(photos, list)
            for photo in photos:
                self.assertEqual(photo['albumId'], 1)
            self._print_result(test_name, response.status_code, f"✓ Успешно. Получено {len(photos)} фотографий")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 22. Проверка получения списка фотографий
    def test_get_all_photos(self):
        test_name = "22. Получение всех фотографий"
        response = requests.get(f"{BASE_URL}/photos")
        
        try:
            self.assertEqual(response.status_code, 200)
            photos = response.json()
            self.assertIsInstance(photos, list)
            self.assertGreater(len(photos), 0)
            self.assertIn('id', photos[0])
            self.assertIn('albumId', photos[0])
            self.assertIn('title', photos[0])
            self._print_result(test_name, response.status_code, f"✓ Успешно. Получено {len(photos)} фотографий")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 23. Проверка получения одной фотографии
    def test_get_single_photo(self):
        test_name = "23. Получение одной фотографии (ID=1)"
        response = requests.get(f"{BASE_URL}/photos/1")
        
        try:
            self.assertEqual(response.status_code, 200)
            photo = response.json()
            self.assertEqual(photo['id'], 1)
            self.assertIn('albumId', photo)
            self.assertIn('title', photo)
            self._print_result(test_name, response.status_code, f"✓ Успешно. Фото: {photo['title'][:30]}...")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 24. Проверка получения списка задач
    def test_get_all_todos(self):
        test_name = "24. Получение всех задач"
        response = requests.get(f"{BASE_URL}/todos")
        
        try:
            self.assertEqual(response.status_code, 200)
            todos = response.json()
            self.assertIsInstance(todos, list)
            self.assertGreater(len(todos), 0)
            self.assertIn('id', todos[0])
            self.assertIn('userId', todos[0])
            self.assertIn('completed', todos[0])
            self._print_result(test_name, response.status_code, f"✓ Успешно. Получено {len(todos)} задач")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 25. Проверка получения одной задачи
    def test_get_single_todo(self):
        test_name = "25. Получение одной задачи (ID=1)"
        response = requests.get(f"{BASE_URL}/todos/1")
        
        try:
            self.assertEqual(response.status_code, 200)
            todo = response.json()
            self.assertEqual(todo['id'], 1)
            self.assertIn('userId', todo)
            self.assertIn('completed', todo)
            self._print_result(test_name, response.status_code, f"✓ Успешно. Задача: {todo['completed']}")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 26. Проверка получения задач пользователя
    def test_get_user_todos(self):
        test_name = "26. Получение задач пользователя (ID=1)"
        response = requests.get(f"{BASE_URL}/users/1/todos")
        
        try:
            self.assertEqual(response.status_code, 200)
            todos = response.json()
            self.assertIsInstance(todos, list)
            for todo in todos:
                self.assertEqual(todo['userId'], 1)
            self._print_result(test_name, response.status_code, f"✓ Успешно. Получено {len(todos)} задач пользователя")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 27. Проверка фильтрации задач по completed статусу
    def test_filter_todos_by_completed(self):
        test_name = "27. Фильтрация задач по статусу completed=true"
        response = requests.get(f"{BASE_URL}/todos?completed=true")
        
        try:
            self.assertEqual(response.status_code, 200)
            todos = response.json()
            self.assertIsInstance(todos, list)
            for todo in todos:
                self.assertTrue(todo['completed'])
            self._print_result(test_name, response.status_code, f"✓ Успешно. Найдено {len(todos)} завершенных задач")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 28. Проверка фильтрации задач по userId
    def test_filter_todos_by_user_id(self):
        test_name = "28. Фильтрация задач по userId=1"
        response = requests.get(f"{BASE_URL}/todos?userId=1")
        
        try:
            self.assertEqual(response.status_code, 200)
            todos = response.json()
            self.assertIsInstance(todos, list)
            for todo in todos:
                self.assertEqual(todo['userId'], 1)
            self._print_result(test_name, response.status_code, f"✓ Успешно. Найдено {len(todos)} задач пользователя 1")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 29. Проверка неверного метода запроса
    def test_invalid_method(self):
        test_name = "29. Проверка неверного метода запроса (PUT на /users)"
        response = requests.put(f"{BASE_URL}/users")
        
        try:
            self.assertIn(response.status_code, [404, 405])
            status_msg = "404 Not Found" if response.status_code == 404 else "405 Method Not Allowed"
            self._print_result(test_name, response.status_code, f"✓ Успешно. Ожидаемая ошибка: {status_msg}")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise
    
    # 30. Проверка запроса с неверным форматом JSON
    def test_invalid_json(self):
        test_name = "30. Проверка запроса с неверным форматом JSON"
        headers = {'Content-Type': 'application/json'}
        response = requests.post(f"{BASE_URL}/posts", data="{ invalid json", headers=headers)
        
        try:
            self.assertEqual(response.status_code, 400)
            self._print_result(test_name, response.status_code, "✓ Успешно. Ожидаемая ошибка 400 Bad Request")
        except AssertionError as e:
            self._print_result(test_name, response.status_code, f"✗ Ошибка: {str(e)}")
            raise

if __name__ == '__main__':
    print("=" * 60)
    print("ЗАПУСК 30 UNIT-ТЕСТОВ ДЛЯ JSONPLACEHOLDER API")
    print("=" * 60)
    print()
    
    # Создаем тестовый набор
    suite = unittest.TestLoader().loadTestsFromTestCase(TestJSONPlaceholderAPI)
    
    # Запускаем тесты с выводом результатов
    runner = unittest.TextTestRunner(verbosity=0)
    result = runner.run(suite)
    
    print()
    print("=" * 60)
    print("ИТОГИ ТЕСТИРОВАНИЯ:")
    print(f"Всего тестов: {result.testsRun}")
    print(f"Успешно: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Провалено: {len(result.failures)}")
    print(f"Ошибок: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("✓ ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО!")
    else:
        print("✗ НЕ ВСЕ ТЕСТЫ ПРОЙДЕНЫ")
    print("=" * 60)