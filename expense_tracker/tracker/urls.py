from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'),
    path('add/', views.add_transaction, name='add_transaction'),
    path('delete/<int:id>/', views.delete_transaction, name='delete_transaction'),
]
