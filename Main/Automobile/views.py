from django.shortcuts import render
from .models import Car
# Create your views here.
def home(request):
    return render(request,'home.html')

def cars(request):
    car_list = Car.objects.all()
    return render(request, "cars.html", {'cars': car_list})



def sales(request):
    return render(request,"sales.html")

def location(request):
    return render(request,"location.html")