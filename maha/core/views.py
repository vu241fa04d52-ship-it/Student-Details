from django.shortcuts import render
from .models import Student

def home(request):

    students = Student.objects.all()

    if request.method == 'POST':

        name = request.POST.get("name")
        rollnumber = request.POST.get("rollnumber")
        dept = request.POST.get("dept")
        mobileno = request.POST.get("mobileno")
        age = request.POST.get("age")

        print("Name:", name)
        print("Roll Number:", rollnumber)
        print("Department:", dept)
        print("Mobile Number:", mobileno)
        print("Age:", age)

    return render(request, 'index.html', {"students": students})

def about(request):
    return render(request, 'about.html')