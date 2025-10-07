from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('users.urls')),       # User registration and list
    path('', include('expenses.urls')),    # Expense summary
]
