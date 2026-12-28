from math import prod

from django.shortcuts import render, redirect
from .models import Produto
from .forms import ProdutoForms
from django.http import HttpResponseRedirect
from django.urls import reverse
# Create your views here.

def Lista_produtos(request):
    produtos = Produto.objects.all()
    context = {
        'produtos': produtos
    }
    return render(request, 'crm/listar_produtos.html', context)

def Manipular_produto(request, pk=None):
    if pk:
        produto = Produto.objects.get(pk=pk)
    else:
        produto = None
        
    if request.method == 'POST':
        form = ProdutoForms(request.POST, request.FILES, instance=produto)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('listar_produtos'))
    else:
        form = ProdutoForms(instance=produto)
    
    context = {
        'form': form,
        'produto': produto,
    }        
    return render(request, 'crm/manipular_produto.html', context)

def Remover_produto(request, pk):
    produto = Produto.objects.get(pk=pk)
    
    if request.method == 'POST':
        produto.delete()
        return redirect('listar_produtos')
    
    context = {
        'produto':produto
    }
    
    return render(request, 'crm/remover_produto.html', context)
    
            