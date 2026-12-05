from django.shortcuts import render
from .models import Course, Teacher


def home_view(request):
    courses = Course.objects.all()
    teachers = Teacher.objects.all()
    return render(request, 'home.html', {
        'kurslar': courses,
        'ustozlar': teachers,
    })


def teachers_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'teacher.html', {'ustozlar': teachers})