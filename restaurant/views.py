from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import MenuItem, Table, Reservation, Order, Inventory

# Create your views here.


# Homepage
def home(request):
    return render(request, 'restaurant/home.html')


# Menu Page
def menu(request):
    items = MenuItem.objects.all()

    return render(request, 'restaurant/menu.html', {
        'items': items
    })


# Table Reservation
@login_required
def reserve_table(request):

    if request.method == 'POST':

        customer_name = request.POST['customer_name']
        table_id = request.POST['table']
        reservation_time = request.POST['reservation_time']

        table = Table.objects.get(id=table_id)

        if table.available:

            Reservation.objects.create(
                customer_name=customer_name,
                table=table,
                reservation_time=reservation_time
            )

            table.available = False
            table.save()

            return render(request, 'restaurant/success.html')

    tables = Table.objects.filter(available=True)

    return render(request, 'restaurant/reservations.html', {
        'tables': tables
    })


# Order Processing
@login_required
def place_order(request):

    if request.method == 'POST':

        customer_name = request.POST['customer_name']
        menu_item_id = request.POST['menu_item']
        quantity = int(request.POST['quantity'])

        menu_item = MenuItem.objects.get(id=menu_item_id)

        Order.objects.create(
            customer_name=customer_name,
            menu_item=menu_item,
            quantity=quantity
        )

        # inventory auto update example
        inventory = Inventory.objects.first()

        if inventory:
            inventory.quantity -= quantity
            inventory.save()

        return render(request, 'restaurant/success.html')

    items = MenuItem.objects.all()

    return render(request, 'restaurant/order.html', {
        'items': items
    })

def signup_view(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        # prevent duplicate usernames
        if User.objects.filter(username=username).exists():

            return render(request, 'restaurant/signup.html', {
                'error': 'Username already exists'
            })

        # create user
        user = User.objects.create_user(
            username=username,
            password=password
        )

        user.save()

        return redirect('login')

    return render(request, 'restaurant/signup.html')

def login_view(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('home')

        else:

            return render(request, 'restaurant/login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'restaurant/login.html')

def logout_view(request):

    logout(request)

    return redirect('home')