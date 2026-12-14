from django.test import TestCase

# Create your tests here.

from django.urls import reverse
from .models import Student

from django.test import TestCase
from .models import Student


class StudentModelTest(TestCase):

    def test_create_student(self):
        student = Student.objects.create(
            name="Snehal",
            age=21,
            email="snehal@example.com",
            department="CSE"
        )

        self.assertEqual(student.name, "Snehal")
        self.assertEqual(student.age, 21)
        self.assertEqual(student.department, "CSE")

    def test_student_string_representation(self):
        student = Student.objects.create(
            name="Ravi",
            age=22,
            email="ravi@example.com",
            department="ECE"
        )

        self.assertEqual(str(student), "Ravi")

class StudentViewTest(TestCase):

    def test_home_view(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'students/home.html')

    def test_about_view(self):
        response = self.client.get(reverse('about'))

        self.assertEqual(response.status_code, 200)

    def test_contact_view(self):
        response = self.client.get(reverse('contact'))

        self.assertEqual(response.status_code, 200)

    def test_address_view(self):
        response = self.client.get(reverse('address'))

        self.assertEqual(response.status_code, 200)

    def test_student_details_view(self):
        response = self.client.get(reverse('details'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['id'], 1)

    def test_go_to_about_view(self):
        response = self.client.get(reverse('go_to_about'))

        self.assertRedirects(response, reverse('about'))

    def test_student_detail_view(self):
        response = self.client.get(
            reverse('student_detail', args=[1])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Student ID: 1')

    def test_template_home_view(self):
        response = self.client.get(reverse('template_home'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'students/home.html')

    def test_template_about_view(self):
        response = self.client.get(reverse('template_about'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'students/about.html')

    def test_template_details_view(self):
        response = self.client.get(reverse('template_details'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'students/details.html')

    def test_template_contact_view(self):
        response = self.client.get(reverse('template_contact'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'students/contact.html')
