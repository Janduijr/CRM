from .forms import ItemVendaFormSet
from django.shortcuts import render, redirect, get_object_or_404
from .models import Produto, Venda
from .forms import ProdutoForms
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.db import transaction
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.db.models import Sum
from django.utils import timezone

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
        produto = get_object_or_404(Produto, pk=pk)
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
    produto = get_object_or_404(Produto, pk=pk)
    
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

@login_required
def Resumo_ganhos(request):
    vendas = Venda.objects.filter(status='confirmado').order_by('data')
    ganho_total = vendas.aggregate(total=Sum('valor_total', default=0))['total']
    vendas_mes = vendas.filter(data__year=timezone.now().year, data__month=timezone.now().month)
    ganho_mes = vendas_mes.aggregate(total=Sum('valor_total', default=0))['total']
    context = {
        'vendas':vendas,
        'ganho_total':ganho_total,
        'ganho_mes': ganho_mes
    }
    return render(request, 'crm/resumo_ganhos.html', context)

def Remover_venda(request, pk):
    venda = get_object_or_404(Venda, pk=pk)
    
    if request.method == 'POST':
        venda.status = 'cancelado'
        venda.save()
        return redirect('ganhos')
    context = {
        'venda':venda
    }
    return render(request, 'crm/remover_venda.html', context)