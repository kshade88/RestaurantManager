from django.shortcuts import render, redirect
from django.views import View
from django.forms import modelform_factory, formset_factory
from inventory.forms import OrderForm, OrderItemFormSet, OrderBuildForm
from inventory.models import StockItem
from inventory.models import Order, OrderItem


def buildOrder(request, pk):
    order = Order.objects.get(pk=pk)
    if request.method == "POST":
        formset = OrderItemFormSet(request.POST, instance=order)
        if formset.is_valid():
            order_items = formset.save(commit=False)
            for item in order_items:
                item.order = order
                item.save()
            return redirect("inventory:order-detail", pk=order.pk)
    else:
        formset = OrderItemFormSet(instance=order)
    return render(request, "inventory/resources/orders/order_item_form.html", {"formset": formset, "order": order})

class OrderBuildView(View):
    template_name = "inventory/resources/orders/order_item_form.html"

    def get(self, request, pk):
        order = Order.objects.get(pk=pk)
        formset = OrderItemFormSet(instance=order)
        return render(request, self.template_name, {"formset": formset, "order": order})

    def post(self, request, pk):
        order = Order.objects.get(pk=pk)
        formset = OrderItemFormSet(request.POST, instance=order)
        if formset.is_valid():
            order_items = formset.save(commit=False)
            for item in order_items:
                item.order = order
                item.save()
            return redirect("inventory:order-detail", pk=order.pk)
        return render(request, self.template_name, {"formset": formset, "order": order})


def order_build_form_view(request):
    OrderItemFormSet = formset_factory(OrderBuildForm, extra=0)
    initial_data = [
        {"stock_item": stock_item} for stock_item in StockItem.objects.all()
    ]
    template = "inventory/resources/orders/order_build_form.html"
    formset = OrderItemFormSet(initial=initial_data)
    if request.method == "POST":
        formset = OrderItemFormSet(request.POST, initial=initial_data)
        if formset.is_valid():
            # Process the formset data here

            print(formset.cleaned_data)
        else:
            print(formset.errors)
    return render(request, template, {"formset": formset})