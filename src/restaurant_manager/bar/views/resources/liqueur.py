from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView, DeleteView
from django.urls import reverse_lazy
from bar.models import Liqueur
from bar.forms import LiqueurForm
from products.models import Product
from products.forms import ProductForm

class LiqueurListView(ListView):
    model = Liqueur
    template_name = 'bar/liqueur/liqueur_list.html'
    context_object_name = 'liqueurs'

class LiqueurDetailView(DetailView):
    model = Liqueur
    template_name = 'bar/liqueur/liqueur_detail.html'
    context_object_name = 'liqueur'

class LiqueurCreateView(View):
    template_name = 'bar/liqueur/liqueur_form.html'

    def get(self, request):

        context = {
            'product_form': ProductForm(),
            'liqueur_form': LiqueurForm(),
        }
        return render(request, self.template_name, context)
    
    def post(self, request):
        product_form = ProductForm(request.POST)
        liqueur_form = LiqueurForm(request.POST)

        if product_form.is_valid() and liqueur_form.is_valid():

            product = product_form.save()

            detail = liqueur_form.save(commit=False)
            detail.product = product
            detail.save()

            return redirect('bar:liqueur-list')
        
        context = {
            'product_form': product_form,
            'liqueur_form': liqueur_form,
         }
        return render(request, self.template_name, context)

class LiqueurUpdateView(View):

    template_name = 'bar/liqueur/liqueur_form.html'

    def get(self, request, pk):
        product = Product.objects.get(pk=pk)
        liqueur_detail = Liqueur.objects.get(product=product)

        product_form = ProductForm(instance=product)
        liqueur_form = LiqueurForm(instance=liqueur_detail)

        context = {
            'product_form': product_form,
            'liqueur_form': liqueur_form,
        }
        return render(request, self.template_name, context)

    def post(self, request, pk):
        product = Product.objects.get(pk=pk)
        liqueur_detail = Liqueur.objects.get(product=product)

        product_form = ProductForm(request.POST, instance=product)
        liqueur_form = LiqueurForm(request.POST, instance=liqueur_detail)

        if product_form.is_valid() and liqueur_form.is_valid():
            product_form.save()
            liqueur_form.save()
            return redirect('bar:liqueur-detail', pk=product.pk)

        context = {
            'product_form': product_form,
            'liqueur_form': liqueur_form,
        }
        return render(request, self.template_name, context)

class LiqueurDeleteView(DeleteView):

    template_name = 'bar/liqueur/liqueur_confirm_delete.html'
    model = Liqueur
    success_url = reverse_lazy('bar:liqueur-list')