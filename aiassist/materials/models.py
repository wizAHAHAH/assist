from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Material(models.Model):
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='materials/')
    text = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    time_created = models.DateTimeField(auto_now_add=True)


class Summary(models.Model):
    material = models.OneToOneField(Material, on_delete=models.CASCADE)
    content = models.TextField()

class Flashcard(models.Model):
    material = models.ForeignKey(Material, on_delete=models.CASCADE)
    question = models.TextField()
    answer = models.TextField()

class QuizQuestion(models.Model):
    material = models.ForeignKey(Material, on_delete=models.CASCADE)

    question = models.TextField()

    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)

    correct_answer = models.CharField(max_length=1)
