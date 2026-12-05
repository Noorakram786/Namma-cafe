from django.db.models import Q ,F ,Sum
from django.http import HttpResponse,Http404
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect,render
from django.urls import reverse
from django.utils import timezone

from .forms import OrderForm
from .models import Dish , Order


# Our "menu" for today. lesson 4 moves this into a real database.


HOURS ={
    "Monday to Friday": "9:00 AM to 10:00 PM",
    "saturday to sunday": "7:00 AM to 11:00 PM",
}

def home(request):
    menu_like=reverse("menu")
    return HttpResponse(f"Welcome to Namma cafe!<a href={menu_like}>view menu</a>")


def dish(request,dish_id):
    dish = get_object_or_404(Dish, id=dish_id)
    return render(request,"order/dish.html", {"dish":dish})

def hello(request):
    name=request.GET.get("name", "guest")
    return HttpResponse(f"Hello,{name}! you sent a {request.method} request to {request.path}")

def menu_page(request):
    dishes = Dish.objects.filter(is_available=True)
    return render(request, "order/menu.html",{"dishes":dishes})

def hello_name(request , name):
    return render(request, "order/name.html", {"name": name})

def about(request): 
    return render(request, "order/about.html", {"hours": HOURS})

def services(request):
    services_list = ["Dine-in","takeaway","Home Delivery","catering"]
    return render(request,"order/services.html",{"services": services_list})

def bill(request,dish_id,qty ):
    dish = get_object_or_404(Dish, id=dish_id)
    total = qty* dish.price 
    return render(request,"order/bill.html", {"dish": dish,"qty": qty,"total":total}) 

def shout(request , word):
    return HttpResponse(f"<h1>shout</h1><p>{word}</p>")

def order_page(request):
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            Order = form.save()
            return redirect("receipt", order_id=Order.id)
        
    else:
            form =OrderForm()
    
    return render(request, "order/place_order.html",{"form":form})

def receipt(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request,"order/receipt.html", {"order" : order})

def order_list(request):
    today= timezone.localdate()
    orders = (Order.objects.filter(created_at__date=today)
             .select_related("dish").order_by("-created_at"))
    totals = orders.aggregate(plates=Sum("quantity"), money=Sum(F("quantity") * F("dish__price")))
    
    return render(request,"order/order_list.html" ,{"orders" :orders , "totals": totals})