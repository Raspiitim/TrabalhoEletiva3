from rest_framework import generics
from .models import Produto, Carrinho, ItemCarrinho
from .serializers import ProdutoSerializer, CarrinhoSerializer, ItemCarrinhoSerializer

# Create your views here.
class ProdutosAPIView(generics.ListCreateAPIView):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer
    
class ProdutoAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer

class CarrinhosAPIView(generics.ListCreateAPIView):
    queryset = Carrinho.objects.all()
    serializer_class = CarrinhoSerializer

class CarrinhoAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Carrinho.objects.all()
    serializer_class = CarrinhoSerializer
    lookup_field = 'codigo'

class ItensCarrinhoAPIView(generics.ListCreateAPIView):
    serializer_class = ItemCarrinhoSerializer

    def get_queryset(self):
        codigo = self.kwargs['codigo']
        return ItemCarrinho.objects.filter(carrinho__codigo=codigo)

    def perform_create(self, serializer):
        codigo = self.kwargs['codigo']
        carrinho = Carrinho.objects.get(codigo=codigo)

        produto = serializer.validated_data["produto"]
        quantidade = serializer.validated_data["quantidade"]

        # Verifica se já existe um item igual no carrinho
        item_existente = ItemCarrinho.objects.filter(
            carrinho=carrinho,
            produto=produto
        ).first()

        if item_existente:
            # Atualiza quantidade ao invés de criar outro item
            item_existente.quantidade += quantidade
            item_existente.save()

            # IMPORTANTÍSSIMO:
            # substituir o serializer.instance pelo item atualizado,
            # assim o DRF retorna ele na resposta e não validated_data!
            serializer.instance = item_existente

        else:
            # Cria o item normalmente
            serializer.save(carrinho=carrinho)

class ItemCarrinhoAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ItemCarrinho.objects.all()
    serializer_class = ItemCarrinhoSerializer
    
class ItemCarrinhoDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ItemCarrinhoSerializer

    def get_queryset(self):
        codigo = self.kwargs["codigo"]
        return ItemCarrinho.objects.filter(carrinho__codigo=codigo)

    def update(self, request, *args, **kwargs):
        item = self.get_object()
        quantidade_nova = request.data.get("quantidade")

        try:
            quantidade_nova = int(quantidade_nova)
        except:
            return Response({"erro": "Quantidade inválida"}, status=400)

        # Se for negativo → remover quantidade
        if quantidade_nova < 0:
            item.quantidade += quantidade_nova  # quantidade_nova é negativa

            # Se zerar ou ficar negativo → remover item
            if item.quantidade <= 0:
                item.delete()
                return Response({"mensagem": "Item removido do carrinho"})

            item.save()
            serializer = self.get_serializer(item)
            return Response(serializer.data)

        # Se for positivo → atualizar normalmente
        return super().update(request, *args, **kwargs)
