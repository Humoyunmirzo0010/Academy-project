from django.urls import path
from .views import mahsulotlar_view, dokonlar_view, about_view

urlpatterns = [
    path('mahsulotlar/', mahsulotlar_view, name='mahsulotlar'),
    path('dokonlar/', dokonlar_view, name='dokonlar'),
    path('about/', about_view, name='about'),
]