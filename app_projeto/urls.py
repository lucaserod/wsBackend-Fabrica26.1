from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name=''),
    path('register/', views.register_view, name='register'),
    path('detail/<int:pk>/', views.detail_view, name='detail'),
    path('update/<int:pk>/', views.update_view, name='update'),
    path('deleted/<int:pk>/', views.delete_view, name='deleted'),
    path('login/', views.login_view, name='login'),
    path('homelogin/', views.home_login_view, name='home_login'),
    path('team/', views.api_fut_view, name='team'),
    path('historico/', views.historico_view, name='historico'),

]