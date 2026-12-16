from django.http import HttpResponse, Http404


def home(request):
    return HttpResponse("<h1>FoodBridge</h1><p>A web based food donation distribution management system.</p>")


def about(request):
    return HttpResponse("<h1>About FoodBridge</h1><p>FoodBridge connects food donors with sites that need meals.</p>")


def detail(request, item_id):
    if item_id > 100:
        raise Http404("Item not found")
    return HttpResponse(f"Item number {item_id}")