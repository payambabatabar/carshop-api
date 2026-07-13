from django.db import models

# Create your models here.
class Car(models.Model):
    name = models.CharField(max_length=50)
    price = models.IntegerField()
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name