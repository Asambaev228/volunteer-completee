from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

class ViewTestCase(TestCase):
    """Тесты для представлений"""
    
    def test_home_page(self):
        """Тест главной страницы"""
        response = self.client.get('/')
        self.assertIn(response.status_code, [200, 302])
    
    def test_admin_redirect(self):
        """Тест редиректа админки"""
        response = self.client.get('/admin/')
        self.assertEqual(response.status_code, 302)
    
    def test_events_page(self):
        """Тест страницы мероприятий"""
        response = self.client.get('/events/')
        self.assertIn(response.status_code, [200, 404])
    
    def test_login_page(self):
        """Тест страницы входа"""
        response = self.client.get('/accounts/login/')
        self.assertIn(response.status_code, [200, 404])
    
    def test_register_page(self):
        """Тест страницы регистрации"""
        response = self.client.get('/accounts/register/')
        self.assertIn(response.status_code, [200, 404])
