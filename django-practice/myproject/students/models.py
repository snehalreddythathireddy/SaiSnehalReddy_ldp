from django.db import models

# Create your models here.
class Student(models.Model):

    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    department = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=10, default="Not provided")

    def __str__(self):
        return self.name