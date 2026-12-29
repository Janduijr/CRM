from django.contrib import admin
from .models import Venda, Produto
# Register your models here.

@admin.register(Venda)
class VendaAdmin(admin.ModelAdmin):
    list_display = ['id', 'vendedor', 'data', 'valor_total']

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'quantidade', 'preco']