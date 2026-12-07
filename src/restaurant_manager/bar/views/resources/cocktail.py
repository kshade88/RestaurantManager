from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView, DeleteView
from django.urls import reverse_lazy
from bar.models import Cocktail
from bar.forms import CocktailForm
from products.models import Product
from products.forms import ProductForm
from bar.services import calculate_cocktail_cost, get_cocktail_ingredient_information, cocktail_cost_plan

class CocktailListView(ListView):
    model = Cocktail
    template_name = 'bar/cocktail/cocktail_list.html'
    context_object_name = 'cocktails'

class CocktailDetailView(DetailView):
    model = Cocktail
    template_name = 'bar/cocktail/cocktail_detail.html'
    context_object_name = 'cocktail'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cocktail_cost'] = calculate_cocktail_cost(self.object)
        context['cocktail_info'] = get_cocktail_ingredient_information(self.object)
        context['ingredient_costs'] = cocktail_cost_plan(self.object)
        return context

class CocktailCreateView(View):

    template_name = 'bar/cocktail/cocktail_form.html'

    def get(self, request):
        product_form = ProductForm()
        cocktail_form = CocktailForm()
        context = {
            'product_form': product_form,
            'cocktail_form': cocktail_form,
        }
        return render(request, self.template_name, context)

    def post(self, request):
        product_form = ProductForm(request.POST)
        cocktail_form = CocktailForm(request.POST)
        if product_form.is_valid() and cocktail_form.is_valid():
            product = product_form.save()
            cocktail = cocktail_form.save(commit=False)
            cocktail.product = product
            cocktail.save()
            return redirect('bar:cocktail-list')
        context = {
            'product_form': product_form,
            'cocktail_form': cocktail_form,
        }
        return render(request, self.template_name, context)

class CocktailUpdateView(View):

    template_name = 'bar/cocktail/cocktail_form.html'

    def get(self, request, pk):
        product = Product.objects.get(pk=pk)
        cocktail_detail = Cocktail.objects.get(product=product)

        product_form = ProductForm(instance=product)
        cocktail_form = CocktailForm(instance=cocktail_detail)

        context = {
            'product_form': product_form,
            'cocktail_form': cocktail_form,
        }
        return render(request, self.template_name, context)

    def post(self, request, pk):
        product = Product.objects.get(pk=pk)
        cocktail_detail = Cocktail.objects.get(product=product)

        product_form = ProductForm(request.POST, instance=product)
        cocktail_form = CocktailForm(request.POST, instance=cocktail_detail)

        if product_form.is_valid() and cocktail_form.is_valid():
            product_form.save()
            cocktail_form.save()
            return redirect('bar:cocktail-detail', pk=product.pk)

        context = {
            'product_form': product_form,
            'cocktail_form': cocktail_form,
        }
        return render(request, self.template_name, context)

class CocktailDeleteView(DeleteView):

    template_name = 'bar/cocktail/cocktail_confirm_delete.html'
    model = Cocktail
    success_url = reverse_lazy('bar:cocktail-list')

class CocktailCostingDetailView(DetailView):

    template_name = 'bar/cocktail/cocktail_costing_detail.html'
    model = Cocktail

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cocktail_cost'] = calculate_cocktail_cost(self.object)
        context['cocktail_info'] = get_cocktail_ingredient_information(self.object)
        context['cost_info'] = cocktail_cost_plan(self.object)
        return context