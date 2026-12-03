from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView, DeleteView
from django.urls import reverse_lazy
from bar.models import Wine
from bar.forms import WineForm
from products.models import Product
from products.forms import ProductForm

class WineListView(ListView):
    model = Wine
    template_name = 'bar/wine/wine_list.html'
    context_object_name = 'wines'

class WineDetailView(DetailView):
    model = Wine
    template_name = 'bar/wine/wine_detail.html'
    context_object_name = 'wine'

class WineCreateView(View):
    template_name = 'bar/wine/wine_form.html'

    def get(self, request):

        context = {
            'product_form': ProductForm(),
            'wine_form': WineForm(),
        }
        return render(request, self.template_name, context)
    
    def post(self, request):
        product_form = ProductForm(request.POST)
        wine_form = WineForm(request.POST)

        if product_form.is_valid() and wine_form.is_valid():

            product = product_form.save()

            detail = wine_form.save(commit=False)
            detail.product = product
            detail.save()

            return redirect('bar:wine-list')
        
        context = {
            'product_form': product_form,
            'wine_form': wine_form,
         }
        return render(request, self.template_name, context)

class WineUpdateView(View):

    template_name = 'bar/wine/wine_form.html'

    def get(self, request, pk):
        product = Product.objects.get(pk=pk)
        wine_detail = Wine.objects.get(product=product)

        product_form = ProductForm(instance=product)
        wine_form = WineForm(instance=wine_detail)

        context = {
            'product_form': product_form,
            'wine_form': wine_form,
        }
        return render(request, self.template_name, context)

    def post(self, request, pk):
        product = Product.objects.get(pk=pk)
        wine_detail = Wine.objects.get(product=product)

        product_form = ProductForm(request.POST, instance=product)
        wine_form = WineForm(request.POST, instance=wine_detail)

        if product_form.is_valid() and wine_form.is_valid():
            product_form.save()
            wine_form.save()
            return redirect('bar:wine-detail', pk=product.pk)

        context = {
            'product_form': product_form,
            'wine_form': wine_form,
        }
        return render(request, self.template_name, context)

class WineDeleteView(DeleteView):

    template_name = 'bar/wine/wine_confirm_delete.html'
    model = Wine
    success_url = reverse_lazy('bar:wine-list')