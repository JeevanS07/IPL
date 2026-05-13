from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def cskdetails(request):
    return HttpResponse('name:Ruthuraj and vice captain:sanji samson')
