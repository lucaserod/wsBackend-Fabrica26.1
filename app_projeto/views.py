import datetime

from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from .models import Usuario, Historico
from .forms import UsuarioForm, LoginForm, ApiForm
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
        return render(request, 'app_projeto/deleted.html')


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



def api_fut_view(request):
    form = ApiForm(request.GET or None)
    team_banco = None

    if request.GET.get('team') and form.is_valid():
        pesquisa = form.cleaned_data['team']

        uri = f'https://v3.football.api-sports.io/teams'

        params = {'search': pesquisa}
        headers = {
            'x-apisports-key': "a5a1c1b761c4966aa2a4f842c13cc296",
            'x-rapidapi-host': "v3.football.api-sports.io"
        }

        try:
            response = requests.get(uri, headers=headers, params=params) #altorizacao
            print(f"Status da API: {response.status_code}") #teste terminal

            if response.status_code == 200:
                dados = response.json()
                resultados = dados.get('response', [])

                if resultados:
                   team = resultados[0]

                   team_banco = { #chave
                       'name': team['team']['name'], #dicionario de traducao, pega a variavel team, name e traduz pra name, crest pra logo, etc
                       'crest': team['team']['logo'], #usa nomes limpos no html
                       'founded': team['team']['founded'],
                       'venue': team['venue']['name'],
                       'tla': team['team']['code'] or "N/A",
                       'website': "https://www.google.com/search?q=" + team['team']['name']
                   }
                   print(f"encontrou o time: {team_banco['name']}") #teste terminal

                   if request.user.is_authenticated:
                      try:
                            usuarioid = Usuario.objects.get(pk=request.session['usuario_id'])
                            Historico.objects.create(
                                usuario=usuarioid,
                                team_name=team_banco['name'],
                                team_logo=team_banco['crest']
                            )
                            print(f"Histórico salvo para o usuário: {usuarioid.first_name}")
                      except Usuario.DoesNotExist:
                            print("Usuário não encontrado para salvar o histórico")

                else:
                    print("nenhum time encontrado")
            else:
                print(f"Erro na resposta da API: {response.status_code}")
        except Exception as erro:
            print(f"Erro ao fazer a requisição: {erro}")

    return render(request, 'app_projeto/team.html',{'form': form, 'team': team_banco})

@login_required
def historico_view(request):
    usuarioid = Usuario.objects.get(pk=request.session['usuario_id'])
    historico = Historico.objects.filter(usuario=usuarioid).order_by('-date_searched')
    return render(request, 'app_projeto/historico.html', {'historico': historico})