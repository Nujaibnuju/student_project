from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    ROLE_CHOICES = (
        ('mentor', 'Mentor'),
        ('student', 'Student'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

class Subject(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class MentorSubject(models.Model):
    mentor = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'mentor'})
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)



class ProfileMentor(models.Model):
    place = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    img = models.ImageField(upload_to='mentor_images/')
    join_date = models.DateField()
    mentor = models.ForeignKey(User, on_delete=models.CASCADE)


class Department(models.Model):

    name = models.CharField(max_length=100)

class Student(models.Model):

    name = models.CharField(max_length=100)
    age  = models.IntegerField()
    gender = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    phone = models.IntegerField()
    img = models.ImageField(upload_to='images/')
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
