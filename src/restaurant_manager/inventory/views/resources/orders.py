from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView, DeleteView, CreateView
from inventory.models import Order, OrderItem
from inventory.forms import OrderForm

class OrderListView(ListView):
    model = Order
    template_name = "inventory/resources/orders/order_list.html"
    context_object_name = "orders"

class OrderDetailView(DetailView):
    model = Order
    template_name = "inventory/resources/orders/order_detail.html" 
    context_object_name = "order"

def order_form_view(request):
    form = OrderForm()
    template = "inventory/resources/orders/order_form.html"
    return render(request, template, {"form": form})

# class OrderCreateView(View):
    
#     template_name = "inventory/resources/orders/order_form.html"

#     form = OrderForm()

    # def get(self, request):
    #     form = OrderForm()
    #     return render(request, self.template_name, {"form": form})

    # def post(self, request):
    #     order_form = OrderForm(request.POST)
    #     if order_form.is_valid():
    #         order = order_form.save()
    #         return redirect("inventory:order-build", pk=order.pk)
    #     return render(request, self.template_name, {"order_form": order_form})
    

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
