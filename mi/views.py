from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
# Create your views here.

def captain(request):
    return HttpResponse ('captain of csk is Rohit Sharma')

def vicecaptain(request):
    return HttpResponse ('vicecaptain of mi is hardik')