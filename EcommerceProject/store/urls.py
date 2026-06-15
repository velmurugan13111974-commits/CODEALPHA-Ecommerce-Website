from django.urls import path
from .views import (
    home,
    register,
    user_login,
    product_detail,
    add_to_cart,
    view_cart,
    checkout
)

urlpatterns = [
    path('', home),
    path('register/', register),
    path('login/', user_login),
    path('product/<int:product_id>/', product_detail),
    path('add-to-cart/<int:product_id>/', add_to_cart),
    path('cart/', view_cart),
    path('checkout/', checkout),
]