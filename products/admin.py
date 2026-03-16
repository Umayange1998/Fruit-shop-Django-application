from django.contrib import admin
from .models import Product
from .models import Offer


class Offeradmin(admin.ModelAdmin):
    list_display = ('code', 'discount')


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock')


admin.site.register(Offer, Offeradmin)
admin.site.register(Product, ProductAdmin)
