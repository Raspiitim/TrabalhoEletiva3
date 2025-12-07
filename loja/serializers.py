from rest_framework import serializers
from .models import Produto, Carrinho, ItemCarrinho

class ProdutoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Produto
        fields = ('id', 'nome', 'descricao', 'preco', 'estoque', 'ativo')
        
class ItemCarrinhoSerializer(serializers.ModelSerializer):
    subtotal = serializers.SerializerMethodField()
    class Meta:
        model = ItemCarrinho
        fields = ('id', 'produto', 'quantidade', 'subtotal')
    def get_subtotal(self, obj):
        return obj.subtotal

class CarrinhoSerializer(serializers.ModelSerializer):
    itens = ItemCarrinhoSerializer(many=True, read_only=True)
    total = serializers.SerializerMethodField()
    class Meta:
        model = Carrinho
        fields = ('codigo', 'criado_em', 'itens', 'total')
    def get_total(self, obj):
        return obj.total
