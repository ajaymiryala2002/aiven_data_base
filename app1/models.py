from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=50)
    pin = models.IntegerField()
    email = models.EmailField(unique=True)
