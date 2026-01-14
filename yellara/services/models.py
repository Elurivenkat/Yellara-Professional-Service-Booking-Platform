from django.db import models
from django.contrib.auth.models import User

class Service(models.Model):
    professional = models.ForeignKey(User, on_delete=models.CASCADE)
    profession = models.CharField(max_length=100)
    price = models.IntegerField()
    availability = models.CharField(max_length=100)

    def __str__(self):
        return self.profession
