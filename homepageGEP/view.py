from django.shortcuts import render

def home(request):
    return render(request, "home.html")

def login_page(request):

    return render(request, "login.html")

def about(request):
    return render(request, "about.html")

def contact(request):
    return render(request, "contact.html")