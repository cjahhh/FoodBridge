from django.http import HttpResponse


def home(request):
    return HttpResponse("<h1>FoodBridge</h1><p>A web based food donation distribution management system.</p>")


def about(request):
    return HttpResponse("<h1>About FoodBridge</h1><p>FoodBridge connects food donors with sites that need meals.</p>")