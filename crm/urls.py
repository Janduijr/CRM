from django.urls import path
from .views import Lista_produtos, Manipular_produto, Remover_produto, Manipular_Venda, Produto_Detalhes, Resumo_ganhos, Remover_venda

urlpatterns = [
    path('', Lista_produtos, name='listar_produtos'),
    path('produto/criar/', Manipular_produto, name='criar_produto'),
    path('produto/editar/<int:pk>', Manipular_produto, name='editar_produto'),
    path('produto/remover/<int:pk>', Remover_produto, name='remover_produto'),
    path('produto/detalhar/<int:pk>', Produto_Detalhes, name='detalhes_produto'),
    path('venda/criar/', Manipular_Venda, name='criar_venda'),
    path('resumo/', Resumo_ganhos, name='ganhos'),
    path('venda/remover/<int:pk>', Remover_venda, name='remover_venda'),
]
