import datetime

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from .models import Usuario
from .forms import UsuarioForm, LoginForm
import requests
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth import login


def home(request):
    return render(request, 'app_projeto/home.html')


# Create your views here.
def register_view(request):
    if request.method == 'GET':
        form = UsuarioForm()
        return render(request, 'app_projeto/register.html', {'form': form})
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save(commit=False)
            usuario.password = make_password(usuario.password)
            usuario.save()
            request.status_code = 201

    else:
        form = UsuarioForm()

    return render(request, 'app_projeto/home.html', {'form': form}) #apos terminar formulario, ou seja, eu tenho que fazer uma parte de login e integrar a api


def list_view(request):
    usuarios = Usuario.objects.all()
    if usuarios:
        return render(request, 'app_projeto/list.html', {'usuarios': usuarios})
    return render(request, 'app_projeto/list.html')


def detail_view(request, pk):
    usuario = Usuario.objects.get(pk=pk)
    if usuario:
        return render(request, 'app_projeto/detail.html', {'usuario': usuario})


# Essas duas views functions nos veremos amanhã no inicio da aula
def delete_view(request, pk):
    usuario = Usuario.objects.get(pk=pk)
    if usuario:
        usuario.delete()
        #  204 No Content Explicação: O servidor processou o pedido com sucesso, mas não devolveu nenhum conteúdo.
        request.status_code = 204
        return redirect('app_projeto/list')


def update_view(request, pk):
    usuario = Usuario.objects.get(pk=pk)
    if request.method == 'GET':
        form = UsuarioForm(instance=usuario)
        return render(request, 'app_projeto/update.html', {'usuario': usuario, 'form': form})
    if request.method == 'POST':
        form = UsuarioForm(request.POST, instance=usuario)
        if form.is_valid():
            usuario = form.save(commit=False)
            usuario.password = make_password(usuario.password)
            usuario.save()
            return redirect('')



def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email'] #cleaned_data serve para verificar se o dado entregue realmente esta no formato certo
            password = form.cleaned_data['password']
            try:
                usuario = Usuario.objects.get(email=email)
                if check_password(password, usuario.password):
                    request.session['usuario_id'] = usuario.pk #iniciacao da sessao manualmente
                    return redirect('home_login')
                else:
                    form.add_error('password', 'Senha incorreta')
            except Usuario.DoesNotExist:
               form.add_error('email', 'Usuário não encontrado')


    else:
        form = LoginForm()
    return render(request, 'app_projeto/login.html', {'form': form})

def home_login_view(request):
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login')
    usuario = Usuario.objects.get(pk=usuario_id)

    return render(request, 'app_projeto/home_login.html' , {'usuario': usuario})