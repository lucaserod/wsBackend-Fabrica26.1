from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
class Usuario (models.Model):
#model é para o banco de dados
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(max_length=254, unique=True)
    age = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(120)])
    password = models.CharField(max_length=128)
    phone = models.CharField(max_length=15)
    infoapi = models.ForeignKey ('Api', null=True, blank=True, on_delete=models.CASCADE)
# Create your models here.



class Api(models.Model):
    info1 = models.CharField(max_length=100)
    info2 = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.info1} - {self.info2}"


# Create your models here.
