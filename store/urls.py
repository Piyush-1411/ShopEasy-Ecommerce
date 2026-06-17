from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('register/', views.register_view, name='register'),

    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),

    path('product/<int:product_id>/', views.product_detail, name='product_detail'),

    path('add_to_cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),

    path('cart/', views.cart_view, name='cart'),

    path('remove_from_cart/<int:cart_id>/', views.remove_from_cart, name='remove_from_cart'), 

    path('checkout/', views.checkout, name='checkout'),  

    path('payment/', views.payment, name='payment'),

    path('order-success/<int:order_id>/', views.order_success, name='order_success'),

    path('invoice/<int:order_id>/', views.invoice, name='invoice'),

    path('track-order/<int:order_id>/', views.track_order, name='track_order'),

    path('orders/', views.order_history, name='order_history'),

    path('cancel-order/<int:order_id>/', views.cancel_order, name='cancel_order'),

    path('wishlist/', views.wishlist, name='wishlist'),

    path('move-to-wishlist/<int:cart_id>/', views.move_to_wishlist, name='move_to_wishlist'),

    path('move-to-cart/<int:wishlist_id>/', views.move_to_cart, name='move_to_cart'),

    path('remove-wishlist/<int:wishlist_id>/', views.remove_wishlist, name='remove_wishlist'),

    path(
    'payment-success/',views.payment_success,name='payment_success'),

    path(
    'payment-failed/',views.payment_failed,name='payment_failed'),

    path(
    'enhance-description/<int:product_id>/',views.enhance_description,name='enhance_description'),

]