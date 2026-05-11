from django.contrib import admin
from .models import MenuItem, Table, Reservation, Inventory, Order
# Register your models here.

admin.site.register(MenuItem)
admin.site.register(Table)
admin.site.register(Reservation)
admin.site.register(Inventory)
admin.site.register(Order)