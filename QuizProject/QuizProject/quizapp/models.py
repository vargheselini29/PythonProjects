from django.db import models
from django.contrib.auth.models import User


# Create your models here.
#Creates a model named Question.
class Question(models.Model):
    question = models.CharField(max_length=200)#stores a quiz question
    option1 = models.CharField(max_length=100)
    option2 = models.CharField(max_length=100)
    option3 = models.CharField(max_length=100)
    option4 = models.CharField(max_length=100)
    answer = models.CharField(max_length=100)
#String Representation
    def __str__(self):
        return self.question
class CSSQuestion(models.Model):
    question = models.CharField(max_length=255)

    option1 = models.CharField(max_length=100)
    option2 = models.CharField(max_length=100)
    option3 = models.CharField(max_length=100)
    option4 = models.CharField(max_length=100)

    answer = models.CharField(max_length=100)

    def __str__(self):
        return self.question
class HTMLQuestion(models.Model):
    question = models.CharField(max_length=255)

    option1 = models.CharField(max_length=100)
    option2 = models.CharField(max_length=100)
    option3 = models.CharField(max_length=100)
    option4 = models.CharField(max_length=100)

    answer = models.CharField(max_length=100)

    def __str__(self):
        return self.question
