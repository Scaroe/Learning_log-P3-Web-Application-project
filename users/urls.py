"""Defines URL patterns for users"""

from django.urls import path, include
from django.contrib.auth import views as auth_views
from. import views

app_name = 'users'
urlpatterns = [
    #include defaul authintification urls
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='learning_logs:index'), name='logout'),
    path('register/', views.register, name='register'),
]