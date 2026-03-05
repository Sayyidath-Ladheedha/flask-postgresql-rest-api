from django.contrib import admin

from django.contrib import admin
from .models import Product, Customer, Cart, CartItem, Order, OrderItem
from .models import ContactMessage

admin.site.register(Product)
admin.site.register(Customer)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(ContactMessage)