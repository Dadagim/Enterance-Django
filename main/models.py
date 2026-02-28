from django.db import models
from django.contrib.auth.models import User
from datetime import datetime

from flask_login import UserMixin
from wtforms import ValidationError


# Create your models here.


class UserInfo(models.Model, UserMixin):
    user_id = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user")
    full_name =models.CharField(max_length=64)
    grade = models.IntegerField()
    department = models.CharField()
    school = models.CharField()
    user_profile = models.ImageField(blank=True, default="image2.jpg")

    def __str__(self):
        return f"<{self.user_id}: {self.full_name}>"


class Exams(models.Model):
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name="Posted_by")
    exam_id = models.IntegerField(primary_key=True)
    subject = models.CharField(max_length=20)
    exam_file = models.FileField(default="file.pdf")
    exam_year = models.IntegerField()

    def __str__(self):
        return f"<{self.exam_id}: {self.exam_year} {self.subject} exam>"

class Question(models.Model):
    exam_id = models.ForeignKey(Exams, on_delete=models.CASCADE, related_name="from_exam")
    question_text = models.CharField(max_length=1000)
    option1 = models.CharField(max_length=1000)
    option2 = models.CharField(max_length=1000)
    option3 = models.CharField(max_length=1000)
    option4 = models.CharField(max_length=1000)
    correct_answer = models.CharField(max_length=7)
    description = models.CharField(max_length=1000)



    def __str__(self):
        return f"<{self.exam_id}: {self.question_text}>"


class Books(models.Model):
    subject = models.CharField(max_length=20)
    grade = models.IntegerField()
    unit_nos = models.IntegerField()
    year_published = models.IntegerField()
    pdf_file = models.FileField()

    def __str__(self):
        return f"<{self.grade}-{self.subject} textbook: {self.year_published}>"

class Units(models.Model):
    unit_no = models.IntegerField()
    book_id = models.ForeignKey(Books, on_delete=models.CASCADE, related_name="unit_of")
    unit_title = models.CharField()
    description = models.CharField()


    def __str__(self):
        return f"unit{self.unit_no}: {self.unit_title} of {self.book_id.subject}"

