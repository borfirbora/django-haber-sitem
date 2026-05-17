from django.urls import path
from . import views

urlpatterns = [
    path('', views.listele, name='liste'),
    path('<int:pk>/',views.detay, name='detay'),
]