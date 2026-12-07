from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView, DeleteView
from django.urls import reverse_lazy
from inventory.models import StockItem
from inventory.forms import StockItemForm
from products.models import Product
from products.forms import ProductForm

class StockItemListView(ListView):
    model = StockItem
    template_name = 'inventory/resources/stock_item/stock_item_list.html'
    context_object_name = 'stock_items'

class StockItemDetailView(DetailView):
    model = StockItem
    template_name = 'inventory/resources/stock_item/stock_item_detail.html'
    context_object_name = 'stock_item'

class StockItemCreateView(View):

    template_name = 'inventory/resources/stock_item/stock_item_form.html'

    def get(self, request):
        product_form = ProductForm()
        stock_item_form = StockItemForm()
        context = {
            'product_form': product_form,
            'stock_item_form': stock_item_form
        }
        return render(request, self.template_name, context)

    def post(self, request):
        product_form = ProductForm(request.POST)
        stock_item_form = StockItemForm(request.POST)
        if product_form.is_valid() and stock_item_form.is_valid():
            product = product_form.save()
            stock_item = stock_item_form.save(commit=False)
            stock_item.product = product
            stock_item.save()
            return redirect('inventory:stock_item_list')
        context = {
            'product_form': product_form,
            'stock_item_form': stock_item_form
        }
        return render(request, self.template_name, context)

class StockItemDeleteView(DeleteView):
    model = StockItem
    template_name = 'inventory/resources/stock_item/stock_item_confirm_delete.html'
    success_url = reverse_lazy('inventory:stock_item_list')
