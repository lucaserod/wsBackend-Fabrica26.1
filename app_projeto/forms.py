from django import forms
from .models import Usuario, Api


#forms é para o usuario
class UsuarioForm(forms.ModelForm): #form.ModelForm é para banco de dados
    class Meta:
        model = Usuario
        fields = ['first_name', 'last_name', 'email', 'age', 'password', 'phone']
        widgets = {   #html
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite seu primeiro nome'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite seu sobrenome'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'exemplo@email.com'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'max': '120'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '(XX) XXXXX-XXXX'}),
        }
        labels = {
            'first_name': 'Primeiro Nome',
            'last_name': 'Sobrenome',
            'email': 'Email',
            'password': 'Senha',
            'age' : 'idade',
            'phone': 'Telefone',
        }


class LoginForm(forms.Form):
    #forms.Form é para formulario simples
#nao tem meta, por ser formulario simples, meta é para ler pro banco
#fields serve para preencher banco
            email = forms.EmailField(label='E-mail', max_length=100)
            password = forms.CharField(label='Senha', max_length=100, widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    #Charfild = logica python, #widget = html, estetica



class ApiForm(forms.ModelForm):
    class Meta:
        model = Api
        fields = ['info1', 'info2']
        widgets = {
            'info1': forms.TextInput(attrs={'class': 'form-control'}),
            'info2': forms.TextInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'info1': 'Informação 1',
            'info2': 'Informação 2',
        }