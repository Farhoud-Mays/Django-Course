from django.urls import path
from . import views

urlpatterns = [
    path('session/', views.session, name='session'),
    path('destroy/', views.destroy, name='destroy'),   
]