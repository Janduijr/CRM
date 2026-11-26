from .models import Produto
from django import forms

class ProdutoForms(forms.ModelForm):
    class Meta:
        model = Produto
        fields = '__all__'