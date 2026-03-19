from django.test import TestCase, Client
from django.urls import reverse


class HomeViewTest(TestCase):
    def setUp(self):
        self.client = Client()

    def test_home_view_status_code(self):
        """Test que la vista home devuelve status 200"""
        response = self.client.get(reverse('core:home'))
        self.assertEqual(response.status_code, 200)

    def test_home_view_template(self):
        """Test que la vista home usa el template correcto"""
        response = self.client.get(reverse('core:home'))
        self.assertTemplateUsed(response, 'core/home.html')

    def test_home_view_context(self):
        """Test que la vista home tiene el contexto correcto"""
        response = self.client.get(reverse('core:home'))
        self.assertIn('mensaje', response.context)
        self.assertIn('descripcion', response.context)
        self.assertIn('caracteristicas', response.context)
