from itertools import product
from django import forms
# from django.shortcuts import render
from django.db.models import F, Sum
from django.shortcuts import render, get_object_or_404, redirect

from .forms import ProductReviewForm

from .models import Product, Cart, CartItem, Order
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout

from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm

from django.contrib import messages
from .models import Product
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import ContactMessage

# Home



from store.models import Product

def home(request):

    featured_products = Product.objects.all()[:8]

    if request.user.is_authenticated:
        form = None
    else:
        form = AuthenticationForm(request, data=request.POST or None)

        if request.method == 'POST' and form.is_valid():
            login(request, form.get_user())
            return redirect('store:home')

    return render(request, 'store/home.html', {
        'form': form,
        'featured_products': featured_products
    })
# Product List
def product_list(request):
    products = Product.objects.all()
    return render(request, 'store/product_list.html', {'products': products})


# Product Detail
# views.py


def product_detail(request, pk):  
    product = get_object_or_404(Product, pk=pk)
    reviews =  product. product_review.all()
    forms = ProductReviewForm()
    return render(request, 'store/product_detail.html', {'product': product ,'reviews' :reviews,'forms':forms})
    

@login_required
def product_review(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        form = ProductReviewForm(request.POST,request.FILES)

        if form.is_valid():
            review = form.save(commit=False)
            review.Product = product
            review.user = request.user
            review.save()

            return redirect('store:product_detail', pk=product.id)
        else:
             reviews =  product. product_review.all()
             return render(request, 'store/product_detail.html', {'product': product ,'reviews' :reviews,'forms':forms})
    else:

        return redirect('store:product_detail', pk=product.id)



@login_required
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)

    items = CartItem.objects.filter(cart=cart)

    grand_total = sum(item.total_price() for item in items)

    return render(request, 'store/cart.html', {
        'items': items,
        'grand_total': grand_total
    })

# @login_required
# def add_to_cart(request, product_id):
#     # print("ADD TO CART CALLED")
#     print("\n\n===== ADD TO CART CALLED =====")
#     print("POST DATA:", request.POST)
#     print("Quantity:", request.POST.get('quantity'))
   
#     product = get_object_or_404(Product, id=product_id)

#     quantity = int(request.POST.get('quantity', 0))

#     cart, created = Cart.objects.get_or_create(user=request.user)

#     cart_item, created = CartItem.objects.get_or_create(
#         cart=cart,
#         product=product
#     )

#     if created:
#         # first time adding product
#         cart_item.quantity = quantity
#     else:
#         # product already exists
#         cart_item.quantity += quantity

#     cart_item.save()

#     return redirect('store:cart')

@login_required
def increase_quantity(request, item_id):
    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user
    )

    item.quantity += 1
    item.save()

    return redirect('store:cart')



@login_required
def decrease_quantity(request, item_id):
    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user
    )

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('store:cart')



@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user
    )

    item.delete()

    return redirect('store:cart')

# Checkout
@login_required
def checkout(request):
    return render(request, 'store/checkout.html')


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user)

    return render(request,
        'store/my_orders.html',
        {'orders': orders}
    )


# Profile
@login_required
def profile(request):
    return render(request, 'store/profile.html')


# Signup




def login_view(request):

    form = AuthenticationForm(request, data=request.POST or None)

    # ✅ show message when redirected by login_required
    if 'next' in request.GET:
        messages.warning(request,
                         "Please login to continue.")

    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)

        # ✅ redirect back to requested page
        next_url = request.GET.get('next')

        if next_url:
            return redirect(next_url)

        return redirect('store:home')

    return render(request, 'store/login.html', {'form': form})




def signup_view(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():   # ✅ validation happens immediately
            user = form.save()
            login(request, user)
            return redirect('store:home')

    else:
        form = UserCreationForm()

    # Bootstrap styling
    for field in form.fields.values():
        field.widget.attrs.update({'class': 'form-control'})

    return render(request, 'store/signup.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('store:home')


def about_view(request):
    return render(request, 'store/about.html')

@login_required
def add_to_cart(request, pk):

    if request.method != "POST":
        return redirect('store:product_list')

    product = get_object_or_404(Product, pk=pk)
    # quantity = int(request.POST.get('quantity', 1))

    cart, _ = Cart.objects.get_or_create(user=request.user)

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity':1}
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()
    else:
        cart_item.save()

    
    return redirect('store:cart')


def contact_view(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        ContactMessage.objects.create(
            name=name,
            email=email,
            message=message
        )

    return render(request, "store/contact.html")



@login_required
def checkout(request):

    cart = Cart.objects.get(user=request.user)
    items = CartItem.objects.filter(cart=cart)

    if request.method == "POST":

        # ✅ create order
        order = Order.objects.create(
            user=request.user,
            address=request.POST.get("address"),
            payment_method=request.POST.get("payment")
        )

        # ✅ move cart items → order
        for item in items:
            order.orderitem_set.create(
                product=item.product,
                quantity=item.quantity,
                price=item.product.price
            )

        # ✅ clear cart
        items.delete()

        return redirect('store:my_orders')

    return render(request, "store/checkout.html", {
        "items": items
    })