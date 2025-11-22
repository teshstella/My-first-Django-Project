from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
#create views as functions
def home(request): #request is simply a parameter
    return HttpResponse("Hello, Django Developer!!")
