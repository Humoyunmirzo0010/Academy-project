from django.shortcuts import render
from .models import Dokon, Mahsulot


def mahsulotlar_view(request):
    return render(request, 'mahsulotlar.html', {'mahsulotlar': Mahsulot.objects.all()})


def dokonlar_view(request):
    return render(request, 'dokonlar.html', {'dokonlar': Dokon.objects.all()})


def about_view(request):
    return render(request, 'about.html')