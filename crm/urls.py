from django.urls import path
from .views import Lista_produtos, Manipular_produto, Remover_produto

urlpatterns = [
    path('', Lista_produtos, name='listar_produtos'),
    path('produto/criar/', Manipular_produto, name='criar_produto'),
    path('produto/editar/<int:pk>', Manipular_produto, name='editar_produto'),
    path('produto/remover/<int:pk>', Remover_produto, name='remover_produto'),
]
