from django.urls import path
from .views import Lista_produtos, Criar_produto, Editar_produto, Remover_produto

urlpatterns = [
    path('listar/', Lista_produtos, name='listar_produtos'),
    path('produto/criar/', Criar_produto, name='criar_produto'),
    path('produto/editar/<int:pk>', Editar_produto, name='editar_produto'),
    path('produto/remover/<int:pk>', Remover_produto, name='remover_produto'),
]
