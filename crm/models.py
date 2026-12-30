from django.db import models
from django.db.models import Sum
from django.conf import settings
from django.core.validators import MinValueValidator
from .validators import validade_tamanho
from django.core.exceptions import ValidationError
# Create your models here.

class Produto(models.Model):
    foto = models.ImageField(upload_to='crm/', blank=True, validators=[validade_tamanho])
    nome = models.CharField(max_length=50)
    descricao = models.CharField(max_length=200)
    preco = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    quantidade = models.PositiveIntegerField()
    
    def __str__(self):
        return self.nome
    
class Venda(models.Model):
    data = models.DateTimeField(auto_now_add=True)
    vendedor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    valor_total = models.DecimalField(max_digits=10, decimal_places=2, editable=False, default=0)
    status = models.CharField(choices=[('cancelado','cancelado'),('confirmado','confirmado')], default='confirmado')

    def calcular_total(self):
        self.valor_total = self.itens.aggregate(total=Sum('valor_subtotal', default=0))['total']
        self.save(update_fields=['valor_total'])

class ItemVenda(models.Model):
    venda = models.ForeignKey(Venda, on_delete=models.PROTECT, related_name='itens')
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT, related_name='itens_venda')
    quantidade = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    valor_subtotal= models.DecimalField(max_digits=10, decimal_places=2, editable=False)
    
    def save(self, *args, **kwargs):
        if self._state.adding:
            self.valor_subtotal = self.produto.preco * self.quantidade
        super().save(*args, **kwargs)
    
    def descontar_estoque(self):
        self.produto.refresh_from_db()
        if self.produto.quantidade >= self.quantidade:
            self.produto.quantidade -= self.quantidade
            self.produto.save()
        else:
            raise ValidationError(
                f"O estoque possui {self.produto.quantidade} {self.produto.nome}!",
            )
        
    def __str__(self):
        return f'{self.produto}({self.quantidade})'