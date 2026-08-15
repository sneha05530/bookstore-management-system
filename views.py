from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import (
    Book, Cart, CartItem, Order, OrderItem, Review, Wishlist
)
import uuid
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User


def home(request):
    books = Book.objects.filter(is_active=True)
    return render(request, 'books/home.html', {'books': books})


def book_list(request):
    books = Book.objects.filter(is_active=True)

    search = request.GET.get('search')

    if search:
        books = books.filter(title__icontains=search)

    return render(request, 'books/book_list.html', {'books': books})


def book_detail(request, slug):
    book = get_object_or_404(Book, slug=slug)
    return render(request, 'books/book_detail.html', {'book': book})


@login_required
def add_to_cart(request, slug):
    book = get_object_or_404(Book, slug=slug)

    cart, created = Cart.objects.get_or_create(user=request.user)

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        book=book
    )

    if not created:
        cart_item.quantity += 1

    cart_item.save()

    return redirect('cart')
@login_required
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.items.all()

    return render(
        request,
        'books/cart.html',
        {
            'cart': cart,
            'items': items
        }
    )
@login_required
def checkout(request):
    cart = Cart.objects.get(user=request.user)
    items = cart.items.all()

    total = cart.get_total()

    if request.method == 'POST':
        shipping_address = request.POST.get('shipping_address')
        payment_method = request.POST.get('payment_method')

        order = Order.objects.create(
            user=request.user,
            order_id=f"ORD-{uuid.uuid4().hex[:8].upper()}",
            total_amount=total,
            shipping_address=shipping_address,
            payment_method=payment_method,
            payment_status='pending',
            order_status='pending'
        )

        for item in items:
            OrderItem.objects.create(
                order=order,
                book=item.book,
                quantity=item.quantity,
                price=item.book.get_discount_price()
            )

        items.delete()

        return render(
            request,
            'books/order_success.html',
            {'order': order}
        )

    return render(
        request,
        'books/checkout.html',
        {
            'cart': cart,
            'items': items,
            'total': total
        }
    )
@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(
        request,
        'books/order_history.html',
        {'orders': orders}
    )
@login_required
def add_review(request, slug):
    book = get_object_or_404(Book, slug=slug)

    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')

        Review.objects.update_or_create(
            book=book,
            user=request.user,
            defaults={
                'rating': rating,
                'comment': comment
            }
        )

        return redirect('book_detail', slug=book.slug)

    reviews = Review.objects.filter(book=book)

    return render(
        request,
        'books/review.html',
        {
            'book': book,
            'reviews': reviews
        }
    )
@login_required
def add_to_wishlist(request, slug):
    book = get_object_or_404(Book, slug=slug)

    Wishlist.objects.get_or_create(
        user=request.user,
        book=book
    )

    return redirect('book_detail', slug=book.slug)
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(
                request,
                'books/register.html',
                {'error': 'Username already exists'}
            )

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)

        return redirect('home')

    return render(request, 'books/register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        return render(
            request,
            'books/login.html',
            {'error': 'Invalid username or password'}
        )

    return render(request, 'books/login.html')


def logout_view(request):
    logout(request)
    return redirect('home')