from django.db import models

# Create your models here.
class rajesh(models.Model):
    name=models.CharField(max_length=50)
    village=models.CharField(max_length=50)
    state=models.CharField(max_length=50)
    phoneno=models.IntegerField()
