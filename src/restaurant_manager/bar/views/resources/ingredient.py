from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView, DeleteView
from django.urls import reverse_lazy
from bar.models import Ingredient
from bar.forms import IngredientForm
from products.models import Product
from products.forms import ProductForm

class IngredientListView(ListView):
    model = Ingredient
    template_name = 'bar/ingredient/ingredient_list.html'
    context_object_name = 'ingredients'

class IngredientDetailView(DetailView):
    model = Ingredient
    template_name = 'bar/ingredient/ingredient_detail.html'
    context_object_name = 'ingredient'

class IngredientCreateView(View):
    template_name = 'bar/ingredient/ingredient_form.html'

    def get(self, request):

        context = {
            'product_form': ProductForm(),
            'ingredient_form': IngredientForm(),
        }
        return render(request, self.template_name, context)
    
    def post(self, request):
        product_form = ProductForm(request.POST)
        ingredient_form = IngredientForm(request.POST)

        if product_form.is_valid() and ingredient_form.is_valid():

            product = product_form.save()

            detail = ingredient_form.save(commit=False)
            detail.product = product
            detail.save()

            return redirect('bar:ingredient-list')
        
        context = {
            'product_form': product_form,
            'ingredient_form': ingredient_form,
         }
        return render(request, self.template_name, context)

class IngredientUpdateView(View):

    template_name = 'bar/ingredient/ingredient_form.html'

    def get(self, request, pk):
        product = Product.objects.get(pk=pk)
        ingredient_detail = Ingredient.objects.get(product=product)

        product_form = ProductForm(instance=product)
        ingredient_form = IngredientForm(instance=ingredient_detail)

        context = {
            'product_form': product_form,
            'ingredient_form': ingredient_form,
        }
        return render(request, self.template_name, context)

    def post(self, request, pk):
        product = Product.objects.get(pk=pk)
        ingredient_detail = Ingredient.objects.get(product=product)

        product_form = ProductForm(request.POST, instance=product)
        ingredient_form = IngredientForm(request.POST, instance=ingredient_detail)

        if product_form.is_valid() and ingredient_form.is_valid():
            product_form.save()
            ingredient_form.save()
            return redirect('bar:ingredient-detail', pk=product.pk)

        context = {
            'product_form': product_form,
            'ingredient_form': ingredient_form,
        }
        return render(request, self.template_name, context)

class IngredientDeleteView(DeleteView):

    template_name = 'bar/ingredient/ingredient_confirm_delete.html'
    model = Ingredient
    success_url = reverse_lazy('bar:ingredient-list')