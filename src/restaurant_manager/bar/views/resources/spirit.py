from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView, DeleteView
from django.urls import reverse_lazy
from bar.models import Spirit
from bar.forms import SpiritForm
from products.models import Product
from products.forms import ProductForm

class SpiritListView(ListView):
    model = Spirit
    template_name = 'bar/spirit/spirit_list.html'
    context_object_name = 'spirits'

class SpiritDetailView(DetailView):
    model = Spirit
    template_name = 'bar/spirit/spirit_detail.html'
    context_object_name = 'spirit'

class SpiritCreateView(View):

    template_name = 'bar/spirit/spirit_form.html'

    def get(self, request):

        context = {
            'product_form': ProductForm(),
            'spirit_form': SpiritForm(),
        }
        return render(request, self.template_name, context)
    
    def post(self, request):
        product_form = ProductForm(request.POST)
        spirit_form = SpiritForm(request.POST)

        if product_form.is_valid() and spirit_form.is_valid():

            product = product_form.save()

            detail = spirit_form.save(commit=False)
            detail.product = product
            detail.save()

            return redirect('bar:spirit-list')
        
        context = {
            'product_form': product_form,
            'spirit_form': spirit_form,
         }
        return render(request, self.template_name, context)

class SpiritUpdateView(View):

    template_name = 'bar/spirit/spirit_form.html'

    def get(self, request, pk):
        product = Product.objects.get(pk=pk)
        spirit_detail = Spirit.objects.get(product=product)

        product_form = ProductForm(instance=product)
        spirit_form = SpiritForm(instance=spirit_detail)

        context = {
            'product_form': product_form,
            'spirit_form': spirit_form,
        }
        return render(request, self.template_name, context)

    def post(self, request, pk):
        product = Product.objects.get(pk=pk)
        spirit_detail = Spirit.objects.get(product=product)

        product_form = ProductForm(request.POST, instance=product)
        spirit_form = SpiritForm(request.POST, instance=spirit_detail)

        if product_form.is_valid() and spirit_form.is_valid():
            product_form.save()
            spirit_form.save()
            return redirect('bar:spirit-detail', pk=product.pk)

        context = {
            'product_form': product_form,
            'spirit_form': spirit_form,
        }
        return render(request, self.template_name, context)

class SpiritDeleteView(DeleteView):
    template_name = 'bar/spirit/spirit_confirm_delete.html'
    model = Spirit
    success_url = reverse_lazy('bar:spirit-list')