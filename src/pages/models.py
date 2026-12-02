from django.db import models

from django.contrib.auth.models import User
# Create your models here.
class CatPhoto(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to= "images/")
    