from math import prod
from .forms import ItemVendaForm, ItemVendaFormSet
from django.shortcuts import render, redirect, get_object_or_404
from .models import Produto, Venda
from .forms import ProdutoForms
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.db import transaction
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError


# Create your views here.

@login_required
def Lista_produtos(request):
    produtos = Produto.objects.all()
    context = {
        'produtos': produtos
    }
    return render(request, 'crm/listar_produtos.html', context)

@login_required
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

@login_required
def Remover_produto(request, pk):
    produto = Produto.objects.get(pk=pk)
    
    if request.method == 'POST':
        produto.delete()
        return redirect('listar_produtos')
    
    context = {
        'produto':produto
    }
    
    return render(request, 'crm/remover_produto.html', context)

@login_required
def Manipular_Venda(request):
    venda = Venda(vendedor=request.user)
    erro = None
    
    if request.method == 'POST':
        formset = ItemVendaFormSet(request.POST, instance=venda)
        if formset.is_valid() and formset.has_changed():
            try:
                with transaction.atomic():
                    venda.save()
                    instacnces = formset.save(commit=False)
                    for x in instacnces:
                        x.descontar_estoque()
                    formset.save()
                    venda.calcular_total()
                return redirect('listar_produtos')
            except ValidationError as e:
                erro = e.messages[0]
    else:
        formset = ItemVendaFormSet()      
    context = {
        'formset':formset,
        'erro':erro,
    }
    return render(request,'crm/manipular_venda.html', context)
    
@login_required
def Produto_Detalhes(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    context = {
        'produto':produto
    }
    return render(request, 'crm/detalhes_produtos.html', context)