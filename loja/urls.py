from django.urls import path
from .views import (
    ProdutosAPIView, ProdutoAPIView,
    CarrinhosAPIView, CarrinhoAPIView,
    ItensCarrinhoAPIView, ItemCarrinhoAPIView,
    ItemCarrinhoDetailAPIView
)

urlpatterns = [
    path('produtos/', ProdutosAPIView.as_view(), name='produtos'),
    path('produtos/<int:pk>/', ProdutoAPIView.as_view(), name='produto'),
    path('carrinhos/', CarrinhosAPIView.as_view(), name='carrinhos'),
    path('carrinhos/<uuid:codigo>/', CarrinhoAPIView.as_view(), name='carrinho'),
    path('carrinhos/<uuid:codigo>/itens/', ItensCarrinhoAPIView.as_view(), name='itens_carrinho'),
    path('itens/<int:pk>/', ItemCarrinhoAPIView.as_view(), name='item_carrinho'),
    path('carrinhos/<uuid:codigo>/itens/', ItensCarrinhoAPIView.as_view()),
    path('carrinhos/<uuid:codigo>/itens/<int:pk>/', ItemCarrinhoDetailAPIView.as_view()),
    
]
