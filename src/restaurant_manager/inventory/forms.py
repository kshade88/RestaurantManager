from django import forms
from django.forms import inlineformset_factory
from .models import StockItem, Order, OrderItem


class StockItemForm(forms.ModelForm):
    class Meta:
        model = StockItem
        exclude = ['product']

class OrderForm(forms.Form):
    distributor = forms.CharField(max_length=255)
    order_date = forms.DateField(widget=forms.SelectDateWidget)


# class OrderForm(forms.ModelForm):
#     class Meta:
#         model = Order
#         fields = "__all__"

OrderItemFormSet = inlineformset_factory(
    parent_model=Order, 
    model=OrderItem, 
    fields="__all__", extra=3)

class OrderBuildForm(forms.Form):
    stock_item = forms.ModelChoiceField(queryset=StockItem.objects.all(), widget=forms.HiddenInput())
    quantity = forms.IntegerField(min_value=0, required=False)

