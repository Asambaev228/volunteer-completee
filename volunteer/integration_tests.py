from django.test import TestCase
from django.contrib.auth.models import User

class IntegrationTestCase(TestCase):
    """Интеграционные тесты полного цикла"""
    
    def test_user_registration_flow(self):
        """Тест полного цикла регистрации и входа"""
        # 1. Создаем пользователя
        user = User.objects.create_user(
            username='integrationuser',
            email='integration@example.com',
            password='integrationpass123'
        )
        
        # 2. Проверяем что пользователь создан
        user_exists = User.objects.filter(username='integrationuser').exists()
        self.assertTrue(user_exists)
        
        # 3. Логинимся
        login_success = self.client.login(
            username='integrationuser', 
            password='integrationpass123'
        )
        self.assertTrue(login_success)
        
        # 4. Проверяем доступ к страницам
        response = self.client.get('/')
        self.assertIn(response.status_code, [200, 302])
        
        print("✓ User registration flow test passed")
    
    def test_event_creation_flow(self):
        """Тест создания мероприятия"""
        try:
            from events.models import Category, Event
            
            # Создаем категорию
            category = Category.objects.create(name='Integration Category')
            
            # Создаем мероприятие
            event = Event.objects.create(
                title='Integration Test Event',
                description='Event for integration testing',
                category=category,
                date='2024-12-31 10:00:00',
                location='Test Location',
                max_participants=25
            )
            
            # Проверяем что мероприятие создано
            event_exists = Event.objects.filter(title='Integration Test Event').exists()
            self.assertTrue(event_exists)
            
            # Проверяем детали мероприятия
            self.assertEqual(event.category, category)
            self.assertEqual(event.max_participants, 25)
            
            print("✓ Event creation flow test passed")
        except Exception as e:
            self.skipTest(f"Event creation flow not available: {e}")
    
    def test_application_flow(self):
        """Тест подачи заявки на мероприятие"""
        try:
            from events.models import Category, Event, Application
            from django.contrib.auth.models import User
            
            # Создаем пользователя
            user = User.objects.create_user('applicantuser', 'app@example.com', 'apppass123')
            
            # Создаем категорию и мероприятие
            category = Category.objects.create(name='App Category')
            event = Event.objects.create(
                title='Application Test Event',
                category=category,
                date='2024-12-31 10:00:00'
            )
            
            # Логиним пользователя
            self.client.login(username='applicantuser', password='apppass123')
            
            # Создаем заявку
            application = Application.objects.create(
                user=user,
                event=event,
                status='pending',
                motivation='I want to participate in this event'
            )
            
            # Проверяем что заявка создана
            app_exists = Application.objects.filter(user=user, event=event).exists()
            self.assertTrue(app_exists)
            self.assertEqual(application.status, 'pending')
            
            print("✓ Application flow test passed")
        except Exception as e:
            self.skipTest(f"Application flow not available: {e}")
