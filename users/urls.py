from django.urls import path
from .views import register_user, get_all_users

urlpatterns = [
    path('register/', register_user, name='register'),
    path('users/', get_all_users, name='all_users'),
]
