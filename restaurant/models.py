from django.db import models

# Create your models here.

# Menu Items
class MenuItem(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='menu_images/')

    def __str__(self):
        return self.name


# Restaurant Tables
class Table(models.Model):
    table_number = models.IntegerField()
    seats = models.IntegerField()
    available = models.BooleanField(default=True)

    def __str__(self):
        return f"Table {self.table_number}"


# Reservations
class Reservation(models.Model):
    customer_name = models.CharField(max_length=200)
    table = models.ForeignKey(Table, on_delete=models.CASCADE)
    reservation_time = models.DateTimeField()

    def __str__(self):
        return self.customer_name


# Inventory
class Inventory(models.Model):
    item_name = models.CharField(max_length=200)
    quantity = models.IntegerField()

    def __str__(self):
        return self.item_name


# Orders
class Order(models.Model):
    customer_name = models.CharField(max_length=200)
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    ordered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name