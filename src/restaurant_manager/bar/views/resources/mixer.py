from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView, DeleteView
from django.urls import reverse_lazy
from bar.models import Mixer
from bar.forms import MixerForm
from products.models import Product
from products.forms import ProductForm

class MixerListView(ListView):
    model = Mixer
    template_name = 'bar/mixer/mixer_list.html'
    context_object_name = 'mixers'

class MixerDetailView(DetailView):
    model = Mixer
    template_name = 'bar/mixer/mixer_detail.html'
    context_object_name = 'mixer'

class MixerCreateView(View):
    template_name = 'bar/mixer/mixer_form.html'

    def get(self, request):

        context = {
            'product_form': ProductForm(),
            'mixer_form': MixerForm(),
        }
        return render(request, self.template_name, context)
    
    def post(self, request):
        product_form = ProductForm(request.POST)
        mixer_form = MixerForm(request.POST)

        if product_form.is_valid() and mixer_form.is_valid():

            product = product_form.save()

            detail = mixer_form.save(commit=False)
            detail.product = product
            detail.save()

            return redirect('bar:mixer-list')
        
        context = {
            'product_form': product_form,
            'mixer_form': mixer_form,
         }
        return render(request, self.template_name, context)

class MixerUpdateView(View):

    template_name = 'bar/mixer/mixer_form.html'

    def get(self, request, pk):
        product = Product.objects.get(pk=pk)
        mixer_detail = Mixer.objects.get(product=product)

        product_form = ProductForm(instance=product)
        mixer_form = MixerForm(instance=mixer_detail)

        context = {
            'product_form': product_form,
            'mixer_form': mixer_form,
        }
        return render(request, self.template_name, context)

    def post(self, request, pk):
        product = Product.objects.get(pk=pk)
        mixer_detail = Mixer.objects.get(product=product)

        product_form = ProductForm(request.POST, instance=product)
        mixer_form = MixerForm(request.POST, instance=mixer_detail)

        if product_form.is_valid() and mixer_form.is_valid():
            product_form.save()
            mixer_form.save()
            return redirect('bar:mixer-detail', pk=product.pk)

        context = {
            'product_form': product_form,
            'mixer_form': mixer_form,
        }
        return render(request, self.template_name, context)

class MixerDeleteView(DeleteView):

    template_name = 'bar/mixer/mixer_confirm_delete.html'
    model = Mixer
    success_url = reverse_lazy('bar:mixer-list')