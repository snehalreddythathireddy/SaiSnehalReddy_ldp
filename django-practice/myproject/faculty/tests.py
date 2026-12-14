from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from .models import Faculty


class FacultyModelTest(TestCase):

    def test_create_faculty(self):
        faculty = Faculty.objects.create(
            name="Rahul",
            email="rahul@example.com",
            experience=5,
            department="CSE",
            is_active=True
        )

        self.assertEqual(faculty.name, "Rahul")
        self.assertEqual(faculty.experience, 5)
        self.assertTrue(faculty.is_active)


from django.test import TestCase
from django.urls import reverse


class FacultyViewTest(TestCase):

    def test_faculty_home(self):
        response = self.client.get(reverse('faculty_home'))

        self.assertEqual(response.status_code, 200)

    def test_faculty_about(self):
        response = self.client.get(reverse('faculty_about'))

        self.assertEqual(response.status_code, 200)

    def test_faculty_contact(self):
        response = self.client.get(reverse('faculty_contact'))

        self.assertEqual(response.status_code, 200)
        self.assertIn('email', response.json())

    def test_faculty_template_home(self):
        response = self.client.get(
            reverse('faculty_template_home')
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'faculty/home.html')

    def test_faculty_template_about(self):
        response = self.client.get(
            reverse('faculty_template_about')
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'faculty/about.html')

    def test_faculty_template_details(self):
        response = self.client.get(
            reverse('faculty_template_details')
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'faculty/details.html')

    def test_faculty_template_contact(self):
        response = self.client.get(
            reverse('faculty_template_contact')
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'faculty/contact.html')
