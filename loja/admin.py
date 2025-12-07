from django.contrib import admin
from loja.models import Produto, Carrinho, ItemCarrinho

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'descricao', 'preco', 'estoque', 'ativo')

@admin.register(Carrinho)
class CarrinhoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'criado_em', 'mostrar_total')

    def mostrar_total(self, obj):
        return f"R$ {obj.total:.2f}"
    mostrar_total.short_description = 'Total'
    mostrar_total.admin_order_field = 'id'

@admin.register(ItemCarrinho)
class ItemCarrinhoAdmin(admin.ModelAdmin):
    list_display = ('carrinho', 'produto', 'quantidade', 'mostrar_subtotal')

    def mostrar_subtotal(self, obj):
        return f"R$ {obj.subtotal:.2f}"
    mostrar_subtotal.short_description = 'Subtotal'