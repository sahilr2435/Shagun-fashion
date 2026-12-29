from django.urls import path
from django.contrib.auth import views as auth_views

from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path(
        'products/',
        views.products,
        name='products'
    ),

    path(
        'product/<int:pk>/',
        views.product_detail,
        name='product_detail'
    ),

    path(
        'cart/',
        views.cart,
        name='cart'
    ),

    path(
        'cart/add/<int:pk>/',
        views.add_to_cart,
        name='add_to_cart'
    ),

    path(
        'cart/remove/<int:pk>/',
        views.remove_from_cart,
        name='remove_from_cart'
    ),

    path(
        'wishlist/',
        views.wishlist_view,
        name='wishlist'
    ),

    path(
        'wishlist/add/<int:pk>/',
        views.add_wishlist,
        name='add_wishlist'
    ),

    path(
        'checkout/',
        views.checkout,
        name='checkout'
    ),

    path(
        'orders/',
        views.orders,
        name='orders'
    ),

    path(
        'register/',
        views.register,
        name='register'
    ),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='store/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path('shop/', views.shop, name='shop'),
]


urlpatterns = [

    path(
        "products/",
        views.products,
        name="products"
    ),

    path(
        "product/<int:product_id>/",
        views.product_detail,
        name="product_detail"
    ),

]

# store/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_views, name='home'),
    path('', views.products, name='products'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('cart/', views.cart, name='cart'),
    path('login/', views.login_views, name='login'),
    path('register/', views.register_views, name='register'),
]