from django.db import models

# Create your models here.

class Messege(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField(max_length=54)
    profession = models.CharField(max_length=30)
    messege = models.TextField(max_length=100)
    
