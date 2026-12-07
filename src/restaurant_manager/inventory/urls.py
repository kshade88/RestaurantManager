from django.urls import path
from inventory.views.resources.stock_item import StockItemListView, StockItemDetailView, StockItemCreateView, StockItemDeleteView
from inventory.views.resources.orders import OrderListView, OrderDetailView, OrderDeleteView, OrderItemListView, OrderItemDetailView, OrderItemDeleteView

app_name = 'inventory'

urlpatterns = [
    # === Resources === #

    # Stock Items URLs
    path('stock-items/', StockItemListView.as_view(), name='stock-item-list'),
    path('stock-items/<int:pk>/', StockItemDetailView.as_view(), name='stock-item-detail'),
    path('stock-items/create/', StockItemCreateView.as_view(), name='stock-item-create'),
    path('stock-items/<int:pk>/delete/', StockItemDeleteView.as_view(), name='stock-item-delete'),
    # Orders URLs
    path('orders/', OrderListView.as_view(), name='order-list'),
    path('orders/<int:pk>/', OrderDetailView.as_view(), name='order-detail'),
    path('orders/<int:pk>/delete/', OrderDeleteView.as_view(), name='order-delete'),
    # Order Items URLs
    path('order-items/', OrderItemListView.as_view(), name='order-item-list'),
    path('order-items/<int:pk>/', OrderItemDetailView.as_view(), name='order-item-detail'),
    path('order-items/<int:pk>/delete/', OrderItemDeleteView.as_view(), name='order-item-delete'),
]