from django.shortcuts import render

from django.http import HttpResponse

def home(request):

    peoples = [
        {'name' : 'Swati Patil', 'age' : 24},
        {'name' : 'Rutuja Shivolikar', 'age' : 26},
        {'name' : 'Pavan Patil', 'age' : 17},
        {'name' : 'Naveen S', 'age' : 28},
        {'name' : 'Amisha T', 'age' : 18},
    ]

    vegetables = ['Pumpkin', 'Tomato', 'Potatoe']


    return render(request, "home/index.html", context = {'page' : 'Django 2026', 'peoples' : peoples, 'vegetables' : vegetables})


def about(request):
     context = {'page' : 'About'}
     return render(request, "home/about.html",context)

def contact(request):
     context = {'page' : 'Contact'}
     return render(request, "home/contact.html", context)

def success_page(request):
    print('*' * 10)
    return HttpResponse("<h1>Hey this is a Success page</h1>")
