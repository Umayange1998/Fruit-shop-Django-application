from django.shortcuts import render
from django.http import HttpResponse
from .models import Product


def index(requet):
    products = Product.objects.all()
    return render(requet, 'index.html', {'products': products})


def new(request):
    return HttpResponse('New')
