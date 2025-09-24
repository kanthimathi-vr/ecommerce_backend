from django.urls import path
from .views import (
    CreateUserView,
    CreateTokenView,
    ProductListView,
    ProductDetailView,
    OrderCreateView,
    OrderHistoryView
)

urlpatterns = [
    # Auth
    path('register/', CreateUserView.as_view(), name='register'),
    path('login/', CreateTokenView.as_view(), name='login'),
    
    # Products
    path('products/', ProductListView.as_view(), name='product-list'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product-detail'),
    
    # Orders
    path('orders/create/', OrderCreateView.as_view(), name='order-create'),
    path('orders/history/', OrderHistoryView.as_view(), name='order-history'),
]