from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView, DeleteView, CreateView
from inventory.models import Order, OrderItem

class OrderListView(ListView):
    model = Order
    template_name = "inventory/resources/orders/order_list.html"
    context_object_name = "orders"

class OrderDetailView(DetailView):
    model = Order
    template_name = "inventory/resources/orders/order_detail.html" 
    context_object_name = "order"

class OrderDeleteView(DeleteView):
    model = Order
    template_name = "inventory/resources/orders/order_confirm_delete.html"
    success_url = "/inventory/orders/"

class OrderItemListView(ListView):
    model = OrderItem
    template_name = "inventory/resources/orders/order_item_list.html"
    context_object_name = "order_items"

class OrderItemDetailView(DetailView):
    model = OrderItem
    template_name = "inventory/resources/orders/order_item_detail.html"
    context_object_name = "order_item"

class OrderItemDeleteView(DeleteView):
    model = OrderItem
    template_name = "inventory/resources/orders/order_item_confirm_delete.html"
    success_url = "/inventory/order-items/"
