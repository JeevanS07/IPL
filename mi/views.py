from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def midetails(request):
    return HttpResponse('Name:jeeva','vicecaptain:salman')