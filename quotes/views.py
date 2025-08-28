from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, 'quotes/index.html')


def create(request):
    return render(request, 'quotes/create.html')