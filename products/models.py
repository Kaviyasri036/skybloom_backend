

# Create your models here.
from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    price = models.FloatField()
    image = models.ImageField(upload_to='products/')
    category = models.CharField(max_length=100)
    is_organic = models.BooleanField(default=True)

    def __str__(self):
        return self.name
