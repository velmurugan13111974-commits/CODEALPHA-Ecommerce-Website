from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login
from django.http import HttpResponse
from .models import Product, Order

def home(request):
    products = Product.objects.all()

    return render(request, 'home.html', {
        'products': products
    })

def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = UserCreationForm()

    return render(request, 'register.html', {
        'form': form
    })

def user_login(request):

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
            return redirect('/')

    return render(request, 'login.html')

def product_detail(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    return render(
        request,
        'product_detail.html',
        {
            'product': product
        }
    )

def product_detail(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    return render(
        request,
        'product_detail.html',
        {
            'product': product
        }
    )

def add_to_cart(request, product_id):

    cart = request.session.get('cart', [])

    cart.append(product_id)

    request.session['cart'] = cart

    return redirect('/')

def view_cart(request):

    cart = request.session.get('cart', [])

    products = Product.objects.filter(id__in=cart)

    return render(
        request,
        'cart.html',
        {
            'products': products
        }
    )

def checkout(request):

    cart = request.session.get('cart', [])

    products = Product.objects.filter(id__in=cart)

    total = sum(product.price for product in products)

    if request.user.is_authenticated:

        Order.objects.create(
            user=request.user,
            total_amount=total
        )

        request.session['cart'] = []

        return render(
            request,
            'success.html',
            {
                'total': total
            }
        )

    return redirect('/login/')    