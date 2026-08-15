from django.contrib import admin
from .models import (
    Author,
    Genre,
    Book,
    Review,
    Cart,
    CartItem,
    Order,
    OrderItem,
    Wishlist,
)


admin.site.register(Author)
admin.site.register(Genre)
admin.site.register(Book)
admin.site.register(Review)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Wishlist)