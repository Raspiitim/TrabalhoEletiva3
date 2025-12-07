import uuid
from django.db import models
from django.db.models import Sum, F

# Create your models here.
class Produto(models.Model):
    id = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    estoque = models.PositiveIntegerField(default=0)
    ativo = models.BooleanField(default=True)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome

    def em_estoque(self):
        return self.estoque > 0

class Carrinho(models.Model):
    codigo = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False
    )
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Carrinho {self.codigo}"

    @property
    def total(self):
        """Retorna o valor total do carrinho."""
        total = self.itens.aggregate(
            total=Sum(F('quantidade') * F('produto__preco'))
        )['total']
        return total or 0


class ItemCarrinho(models.Model):
    carrinho = models.ForeignKey(
        Carrinho,
        on_delete=models.CASCADE,
        related_name='itens'
    )
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField(default=1)

    class Meta:
        unique_together = ('carrinho', 'produto')  # evita duplicar o mesmo produto

    def __str__(self):
        return f"{self.quantidade}x {self.produto.nome}"

    @property
    def subtotal(self):
        return self.quantidade * self.produto.preco
