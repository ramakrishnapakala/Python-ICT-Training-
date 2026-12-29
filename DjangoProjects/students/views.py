from django.shortcuts import render
from . models import Student
# Create your views here.
def homepage(request):
     return render(request,'home.html') 
# students data 
def students(request):
     student = Student.objects.all()
     return render(request,'students_list.html',{"student":student})