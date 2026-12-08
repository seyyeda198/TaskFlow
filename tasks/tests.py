
from django.test import TestCase
from django.urls import reverse


class TaskFlowTest(TestCase):

    def test_home_page(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'tasks/home.html')

    def test_add_task_page(self):
        response = self.client.get(reverse('add_task'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'tasks/add_task.html')

    def test_success_page(self):
        response = self.client.get(reverse('success'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'tasks/success.html')

    def test_invalid_task_form(self):
        form_data = {
            'title': 'Hi',
            'description': 'Short',
            'priority': 'Low'
        }

        response = self.client.post(reverse('add_task'), form_data)

        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context['form'].is_valid())

    def test_valid_task_form(self):
        form_data = {
            'title': 'Buy groceries',
            'description': 'Purchase milk and bread',
            'priority': 'High'
        }

        response = self.client.post(reverse('add_task'), form_data)

        self.assertRedirects(response, reverse('success'))
