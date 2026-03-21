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
# Create your models here.





class Historico(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    team_name = models.CharField(max_length=100)
    team_logo = models.URLField()
    date_searched = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_searched']

    def __str__(self):
        return f"{self.usuario.first_name} buscou {self.team_name} em {self.date_searched.strftime('%Y-%m-%d %H:%M:%S')}"


# Create your models here.
