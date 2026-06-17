from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages

from .models import Product, Cart, Order, Wishlist
from .forms import RegisterForm

from datetime import timedelta
from django.utils import timezone

import razorpay
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt

from .ai_utils import generate_description

def home(request):

    category = request.GET.get('category')
    search_query = request.GET.get('q')

    products = Product.objects.all()

    if category:
        products = products.filter(category=category)

    if search_query:
        products = products.filter(name__icontains=search_query)

    categories = Product.CATEGORY_CHOICES

    return render(request, 'store/home.html', {
        'products': products,
        'categories': categories,
        'selected_category': category,
        'search_query': search_query
    })


def product_detail(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    return render(request, 'store/product_detail.html', {
        'product': product
    })


def register_view(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('home')

    else:
        form = RegisterForm()

    return render(request, 'store/register.html', {
        'form': form
    })


def login_view(request):

    if request.method == 'POST':

        form = AuthenticationForm(data=request.POST)

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'store/login.html', {
        'form': form
    })


def logout_view(request):

    logout(request)

    return redirect('home')

def add_to_cart(request, product_id):

    if not request.user.is_authenticated:
        return redirect('login')

    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':

        quantity = int(request.POST.get('quantity', 1))
        size = request.POST.get('size', '')
        action = request.POST.get('action')

        # Check stock before adding to cart
        if product.stock == 0:
            messages.error(request, "Product is currently unavailable.")
            return redirect('product_detail', product_id=product.id)

        cart_item, created = Cart.objects.get_or_create(
    user=request.user,
    product=product
)

        if created:

            if quantity > product.stock:

                messages.error(
                    request,
                    "Requested quantity is unavailable."
                )

                return redirect(
                    'product_detail',
                    product_id=product.id
                )

            cart_item.quantity = quantity

        else:

            if cart_item.quantity + quantity > product.stock:

                messages.warning(
                request,
                f"Only {product.stock} item(s) are available in stock."
            )

            return redirect(
                'product_detail',
                product_id=product.id
            )

            cart_item.quantity += quantity

        cart_item.save()

        if action == 'buy_now':
            return redirect('cart')

        return redirect('product_detail', product_id=product.id)
    return redirect('product_detail', product_id=product.id)

def cart_view(request):

    if not request.user.is_authenticated:

        return redirect('login')

    cart_items = Cart.objects.filter(
        user=request.user
    )

    total = 0

    for item in cart_items:
        total += item.product.price * item.quantity

    return render(request, 'store/cart.html', {
        'cart_items': cart_items,
        'total': total
    })


def remove_from_cart(request, cart_id):

    if not request.user.is_authenticated:

        return redirect('login')

    cart_item = get_object_or_404(
        Cart,
        id=cart_id,
        user=request.user
    )

    cart_item.delete()

    return redirect('cart')


def checkout(request):

    if not request.user.is_authenticated:
        return redirect('login')

    cart_items = Cart.objects.filter(user=request.user)

    if not cart_items:
        return redirect('cart')

    total = 0

    for item in cart_items:
        total += item.product.price * item.quantity

    if request.method == 'POST':

        full_name = request.POST.get('full_name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        city = request.POST.get('city')
        pincode = request.POST.get('pincode')

        request.session['checkout_data'] = {
            'full_name': full_name,
            'phone': phone,
            'address': address,
            'city': city,
            'pincode': pincode,
            'total': str(total)
        }

        return redirect('payment')

    return render(request, 'store/checkout.html', {
        'cart_items': cart_items,
        'total': total
    })

def payment(request):

    if not request.user.is_authenticated:
        return redirect('login')

    checkout_data = request.session.get('checkout_data')

    if not checkout_data:
        return redirect('cart')

    if request.method == 'POST':

        payment_method = request.POST.get('payment_method')

        # COD FLOW
        if payment_method == 'cod':

            cart_items = Cart.objects.filter(
                user=request.user
            )

            order = Order.objects.create(
                user=request.user,
                total_price=checkout_data['total'],
                full_name=checkout_data['full_name'],
                phone=checkout_data['phone'],
                address=checkout_data['address'],
                city=checkout_data['city'],
                pincode=checkout_data['pincode'],
                payment_method='cod',
                payment_status='pending',
                status='confirmed',
                delivery_date=timezone.now().date() + timedelta(days=5)
            )

            for item in cart_items:

                product = item.product

                product.stock -= item.quantity
                product.save()

                order.products.add(product)

            cart_items.delete()

            return redirect(
                'order_success',
                order.id
            )

        # RAZORPAY FLOW
        elif payment_method == 'razorpay':

            client = razorpay.Client(
                auth=(
                    settings.RAZORPAY_KEY_ID,
                    settings.RAZORPAY_KEY_SECRET
                )
            )

            amount = int(float(checkout_data['total']) * 100)

            razorpay_order = client.order.create({
                "amount": amount,
                "currency": "INR",
                "payment_capture": "1"
            })

            return render(
                request,
                'store/razorpay_payment.html',
                {
                    'razorpay_order_id': razorpay_order['id'],
                    'amount': amount,
                    'key': settings.RAZORPAY_KEY_ID,
                    'checkout_data': checkout_data
                }
            )

    return render(
        request,
        'store/payment.html',
        {
            'checkout_data': checkout_data
        }
    )


def invoice(request, order_id):

    if not request.user.is_authenticated:

        return redirect('login')

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    return render(request, 'store/invoice.html', {
        'order': order
    })


def order_success(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    return render(
        request,
        'store/order_success.html',
        {
            'order': order
        }
    )

def track_order(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    return render(request, 'store/track_order.html', {
        'order': order
    })

def order_history(request):

    if not request.user.is_authenticated:
        return redirect('login')

    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'store/order_history.html', {
        'orders': orders
    })


def cancel_order(request, order_id):

    if not request.user.is_authenticated:
        return redirect('login')

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    if order.status in ['pending', 'confirmed']:
        order.status = 'cancelled'
        order.save()

    return redirect('order_history')

def wishlist(request):

    items = Wishlist.objects.filter(
        user=request.user
    )

    return render(
        request,
        'store/wishlist.html',
        {
            'items': items
        }
    )

def move_to_wishlist(request, cart_id):

    cart_item = get_object_or_404(
        Cart,
        id=cart_id,
        user=request.user
    )

    Wishlist.objects.get_or_create(
        user=request.user,
        product=cart_item.product
    )

    cart_item.delete()

    return redirect('cart')

def move_to_cart(request, wishlist_id):

    wishlist_item = get_object_or_404(
        Wishlist,
        id=wishlist_id,
        user=request.user
    )

    Cart.objects.get_or_create(
        user=request.user,
        product=wishlist_item.product
    )

    wishlist_item.delete()

    return redirect('wishlist')

def remove_wishlist(request, wishlist_id):

    item = get_object_or_404(
        Wishlist,
        id=wishlist_id,
        user=request.user
    )

    item.delete()

    return redirect('wishlist')


@csrf_exempt
def payment_success(request):

    if request.method != 'POST':
        return redirect('cart')

    client = razorpay.Client(
        auth=(
            settings.RAZORPAY_KEY_ID,
            settings.RAZORPAY_KEY_SECRET
        )
    )

    razorpay_order_id = request.POST.get(
        'razorpay_order_id'
    )

    razorpay_payment_id = request.POST.get(
        'razorpay_payment_id'
    )

    razorpay_signature = request.POST.get(
        'razorpay_signature'
    )

    try:

        getattr(client, 'utility').verify_payment_signature({
            'razorpay_order_id': razorpay_order_id,
            'razorpay_payment_id': razorpay_payment_id,
            'razorpay_signature': razorpay_signature
        })

    except Exception:

        return render(
            request,
            'store/payment_failed.html'
        )

    checkout_data = request.session.get(
        'checkout_data'
    )

    cart_items = Cart.objects.filter(
        user=request.user
    )

    order = Order.objects.create(
        user=request.user,
        total_price=checkout_data['total'],
        full_name=checkout_data['full_name'],
        phone=checkout_data['phone'],
        address=checkout_data['address'],
        city=checkout_data['city'],
        pincode=checkout_data['pincode'],
        payment_method='razorpay',
        payment_status='paid',
        razorpay_order_id=razorpay_order_id,
        razorpay_payment_id=razorpay_payment_id,
        status='confirmed',
        delivery_date=timezone.now().date() + timedelta(days=5)
    )

    for item in cart_items:

        product = item.product

        # Reduce stock
        product.stock -= item.quantity
        product.save()

        # Add product to order
        order.products.add(product)

    # Remove items from cart

    cart_items.delete()

    return redirect(
        'order_success',
        order.id
    )

def payment_failed(request):
    return render(
        request,
        'store/payment_failed.html'
    )

def enhance_description(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    if not product.ai_description:

        product.ai_description = generate_description(
            product.name,
            product.category
        )

        product.save()

    return render(
        request,
        'store/product_detail.html',
        {
            'product': product
        }
    )