from django.db import models


class Car(models.Model):
    name = models.CharField(max_length=255)
    model = models.CharField(max_length=255)
    year = models.ImageField()
    price = models.ImageField()
    image = models.ImageField(upload_to='images/')

    def __str__(self):
        return self.name
