from .models import Produto, Venda, ItemVenda
from django import forms
from django.forms import inlineformset_factory

class ProdutoForms(forms.ModelForm):
    class Meta:
        model = Produto
        fields = '__all__'
        
class ItemVendaForm(forms.ModelForm):
    class Meta:
        model = ItemVenda
        fields = ['produto','quantidade']
        widgets = {
            'produto': forms.Select(attrs={'class': 'form-select'}),
            'quantidade': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }


ItemVendaFormSet = inlineformset_factory(
    Venda,
    ItemVenda,
    fields = ['produto','quantidade'],
    extra=3,
    min_num=0,
)