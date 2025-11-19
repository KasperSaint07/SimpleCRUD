from django.contrib import admin
from .models import Category, Sock, Cart, CartItem

admin.site.register(Category)
admin.site.register(Sock)
admin.site.register(Cart)
admin.site.register(CartItem)
