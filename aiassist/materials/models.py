from django.db import models

# Create your models here.
class Material(models.Model):
    title = models.CharField(max_length=255)
    text = models.TextField()