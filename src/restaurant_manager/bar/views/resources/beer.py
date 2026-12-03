from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView, DeleteView
from django.urls import reverse_lazy
from bar.models import Beer
from bar.forms import BeerForm
from products.models import Product
from products.forms import ProductForm

class BeerListView(ListView):
    model = Beer
    template_name = 'bar/beer/beer_list.html'
    context_object_name = 'beers'

class BeerDetailView(DetailView):
    model = Beer
    template_name = 'bar/beer/beer_detail.html'
    context_object_name = 'beer'

class BeerCreateView(View):
    template_name = 'bar/beer/beer_form.html'

    def get(self, request):

        context = {
            'product_form': ProductForm(),
            'beer_form': BeerForm(),
        }
        return render(request, self.template_name, context)
    
    def post(self, request):
        product_form = ProductForm(request.POST)
        beer_form = BeerForm(request.POST)

        if product_form.is_valid() and beer_form.is_valid():

            product = product_form.save()

            detail = beer_form.save(commit=False)
            detail.product = product
            detail.save()

            return redirect('bar:beer-list')
        
        context = {
            'product_form': product_form,
            'beer_form': beer_form,
         }
        return render(request, self.template_name, context)

class BeerUpdateView(View):

    template_name = 'bar/beer/beer_form.html'

    def get(self, request, pk):
        product = Product.objects.get(pk=pk)
        beer_detail = Beer.objects.get(product=product)

        product_form = ProductForm(instance=product)
        beer_form = BeerForm(instance=beer_detail)

        context = {
            'product_form': product_form,
            'beer_form': beer_form,
        }
        return render(request, self.template_name, context)

    def post(self, request, pk):
        product = Product.objects.get(pk=pk)
        beer_detail = Beer.objects.get(product=product)

        product_form = ProductForm(request.POST, instance=product)
        beer_form = BeerForm(request.POST, instance=beer_detail)

        if product_form.is_valid() and beer_form.is_valid():
            product_form.save()
            beer_form.save()
            return redirect('bar:beer-detail', pk=product.pk)

        context = {
            'product_form': product_form,
            'beer_form': beer_form,
        }
        return render(request, self.template_name, context)
    
class BeerDeleteView(DeleteView):
    template_name = 'bar/beer/beer_confirm_delete.html'
    model = Beer
    success_url = reverse_lazy('bar:beer-list') 