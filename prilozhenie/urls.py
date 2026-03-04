from django.urls import path
from . import views

app_name = 'prilozhenie'

urlpatterns = [
    
    path('register/', views.register, name='register'),
    path('login/', views.product_login, name='product_login'),
    path('catalog/', views.product_list, name='product_list'),
    path('catalog/<int:pk>/', views.product_detail, name='product_detail'),

    path('cart/', views.cart_view, name='cart_view'),

    path('cart/add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/update/<int:item_id>/', views.cart_update, name='cart_update'),
    path('cart/remove/<int:item_id>/', views.cart_remove, name='cart_remove'),
    path('logout/', views.user_logout, name='user_logout'),
]