from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView, DeleteView
from django.urls import reverse_lazy
from bar.models import Garnish
from bar.forms import GarnishForm
from products.models import Product
from products.forms import ProductForm

class GarnishListView(ListView):
    model = Garnish
    template_name = 'bar/garnish/garnish_list.html'
    context_object_name = 'garnishes'

class GarnishDetailView(DetailView):
    model = Garnish
    template_name = 'bar/garnish/garnish_detail.html'
    context_object_name = 'garnish'

class GarnishCreateView(View):
    template_name = 'bar/garnish/garnish_form.html'

    def get(self, request):

        context = {
            'product_form': ProductForm(),
            'garnish_form': GarnishForm(),
        }
        return render(request, self.template_name, context)
    
    def post(self, request):
        product_form = ProductForm(request.POST)
        garnish_form = GarnishForm(request.POST)

        if product_form.is_valid() and garnish_form.is_valid():

            product = product_form.save()

            detail = garnish_form.save(commit=False)
            detail.product = product
            detail.save()

            return redirect('bar:garnish-list')
        
        context = {
            'product_form': product_form,
            'garnish_form': garnish_form,
         }
        return render(request, self.template_name, context) 

class GarnishUpdateView(View):

    template_name = 'bar/garnish/garnish_form.html'

    def get(self, request, pk):
        product = Product.objects.get(pk=pk)
        garnish_detail = Garnish.objects.get(product=product)

        product_form = ProductForm(instance=product)
        garnish_form = GarnishForm(instance=garnish_detail)

        context = {
            'product_form': product_form,
            'garnish_form': garnish_form,
        }
        return render(request, self.template_name, context)

    def post(self, request, pk):
        product = Product.objects.get(pk=pk)
        garnish_detail = Garnish.objects.get(product=product)

        product_form = ProductForm(request.POST, instance=product)
        garnish_form = GarnishForm(request.POST, instance=garnish_detail)

        if product_form.is_valid() and garnish_form.is_valid():
            product_form.save()
            garnish_form.save()
            return redirect('bar:garnish-detail', pk=product.pk)

        context = {
            'product_form': product_form,
            'garnish_form': garnish_form,
        }
        return render(request, self.template_name, context)

class GarnishDeleteView(DeleteView):

    template_name = 'bar/garnish/garnish_confirm_delete.html'
    model = Garnish
    success_url = reverse_lazy('bar:garnish-list')