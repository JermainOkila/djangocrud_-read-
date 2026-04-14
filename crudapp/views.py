from django.shortcuts import render,redirect
from .models import Student


# Create your views here.
def index (request):
    data = Student.objects.all()
    context = {'data': data}
    return render(request, 'index.html', context)

def insert(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        age = request.POST.get("age")
        gender = request.POST.get("gender")
        student = Student(name=name, email=email, age=age, gender=gender)

        student.save()
        return redirect("index")  #you can put either index or a forward slash(/) inside the quotes  
    return render(request, "index.html")

