from django.shortcuts import render,redirect
from .models import student

# Create your views here.

def add_student(request):
    if request.method == "POST":
        name = request.POST['name']
        roll_num = request.POST['roll_num']

        student.objects.create(
            name=name,
            roll_num=roll_num
        )
    return render(request,"add_student.html")