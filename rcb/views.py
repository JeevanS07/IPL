from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def rcbdetails(request):
    return HttpResponse('<h1>name:madhu,2.prashanth</h1>')
