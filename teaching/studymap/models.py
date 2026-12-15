from django.db import models
from django.contrib.auth.models import User


class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    student_class = models.CharField(max_length=20)
    syllabus = models.CharField(max_length=30)

    def __str__(self):
        return self.user.username

# Create your models here.
