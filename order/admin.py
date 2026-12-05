
from django.contrib import admin

# Register your models here

from .models import Dish, Order

admin.site.register(Dish)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display=["customer_name","dish","quantity","parcel","total","created_at"]