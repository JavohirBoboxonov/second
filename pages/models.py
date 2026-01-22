from django.db import models

# Create your models here.
class Home(models.Model):
    category = models.CharField(max_length=50)
    where = models.CharField(max_length=50)
    lift = models.BooleanField(default=True)
    parking = models.BooleanField(default=False)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    desc = models.TextField(max_length=250)

    def __str__(self):
        return self.category