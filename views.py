from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import LoginForm
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q
from django.shortcuts import render
from .models import Product
from .models import (
    Product,
    Category,
    CartItem,
    Wishlist,
    Order,
    OrderItem
)


def home(request):
    featured = Product.objects.filter(is_featured=True)[:8]
    products = Product.objects.all()[:8]
    categories = Category.objects.all()

    return render(request, 'store/home.html', {
        'featured': featured,
        'products': products,
        'categories': categories
    })


def products(request):
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')

    product_list = Product.objects.all()

    if query:
        product_list = product_list.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )

    if category_id:
        product_list = product_list.filter(category_id=category_id)

    categories = Category.objects.all()

    return render(request, 'store/products.html', {
        'products': product_list,
        'categories': categories,
        'query': query
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)

    return render(request, 'store/product_detail.html', {
        'product': product
    })


@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)

    item, created = CartItem.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        item.quantity += 1

    item.save()

    return redirect('cart')


@login_required
def cart(request):
    items = CartItem.objects.filter(user=request.user)

    total = sum(item.total_price() for item in items)

    return render(request, 'store/cart.html', {
        'items': items,
        'total': total
    })


@login_required
def remove_from_cart(request, pk):
    item = get_object_or_404(
        CartItem,
        pk=pk,
        user=request.user
    )

    item.delete()

    return redirect('cart')


@login_required
def add_wishlist(request, pk):
    product = get_object_or_404(Product, pk=pk)

    Wishlist.objects.get_or_create(
        user=request.user,
        product=product
    )

    return redirect('wishlist')


@login_required
def wishlist_view(request):
    items = Wishlist.objects.filter(user=request.user)

    return render(request, 'store/wishlist.html', {
        'items': items
    })


@login_required
def checkout(request):

    items = CartItem.objects.filter(user=request.user)

    if not items.exists():
        return redirect('cart')

    total = sum(item.total_price() for item in items)

    if request.method == 'POST':

        order = Order.objects.create(
            user=request.user,
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            pincode=request.POST.get('pincode'),
            total_amount=total
        )

        for item in items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.final_price
            )

        items.delete()

        return redirect('orders')

    return render(request, 'store/checkout.html', {
        'items': items,
        'total': total
    })


@login_required
def orders(request):
    order_list = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'store/orders.html', {
        'orders': order_list
    })


def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('home')

    else:
        form = UserCreationForm()

    return render(request, 'store/register.html', {
        'form': form
    })

def shop(request):
    products = Product.objects.all()

    return render(request, 'store/shop.html',{
        'products': products
    })



from django.shortcuts import render, get_object_or_404
from .models import Product, Category


def products(request):

    query = request.GET.get("q", "")
    category_id = request.GET.get("category", "")

    product_list = Product.objects.all()
    categories = Category.objects.all()

    # Search
    if query:
        product_list = product_list.filter(
            name__icontains=query
        )

    # Category filter
    if category_id:
        product_list = product_list.filter(
            category_id=category_id
        )

    context = {
        "products": product_list,
        "categories": categories,
        "query": query,
    }

    return render(
        request,
        "store/products.html",
        context
    )


def product_detail(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    return render(
        request,
        "store/product_detail.html",
        {"product": product}
    )

def home_views(request):
 return render(request,'store/home.html')

def login_views(request):
    return render(request,'store/login.html')

def register_views(request):
    return render(request, 'store/register.html')

from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import LoginForm


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = LoginForm()

    return render(request, 'store/login.html', {'form': form})