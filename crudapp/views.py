from django.shortcuts import render,redirect
from .models import Student


# Create your views here.
# shows the landing page and helps you key in data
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

# enables you to update/edit the data in the table

def update(request, id):
    if request.method == "POST":
     name = request.POST.get("name")
     email = request.POST.get("email")
     age = request.POST.get("age")
     gender = request.POST.get("gender")

     edit=Student.objects.get(id=id)
     edit.name=name
     edit.email=email
     edit.age=age
     edit.gender=gender
     edit.save()
     return redirect("index")   # can be either index or a forward slash(/) inside the quotes, the forward slash indicates that it takes you back to the landing page, inour case the 'index page'
    d = Student.objects.get(id=id)
    context = {"d":d}
    return render(request, "edit.html", context)

def delete (request, id):
   d = Student.objects.get(id=id)
   d.delete()
   return redirect("index")
   return render(request, "") 

