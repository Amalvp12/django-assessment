from django.urls import path
from .views import expense_summary

urlpatterns = [
    path('expenses/summary/', expense_summary, name='expense_summary'),
]
