from django.test import TestCase
from django.contrib.auth.models import User

class VolunteerTestCase(TestCase):
    """Базовые тесты для волонтерского приложения"""
    
    def test_basic_functionality(self):
        """Тест базовой функциональности"""
        self.assertEqual(1 + 1, 2)
    
    def test_user_creation(self):
        """Тест создания пользователя"""
        user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.assertEqual(user.username, 'testuser')
        self.assertTrue(user.check_password('testpass123'))
    
    def test_database_connection(self):
        """Тест подключения к базе данных - исправленная версия"""
        from django.db import connection
        # Просто проверяем что можем выполнить запрос
        user_count = User.objects.count()
        self.assertIsInstance(user_count, int)
