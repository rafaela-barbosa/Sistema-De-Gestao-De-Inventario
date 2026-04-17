from django.shortcuts import render
from django.http import JsonResponse
from .models import Produto, Categoria, ProdutosDescartados, ItemEstoque

# Create your views here.
def listar_produtos(request):
    produtos = Produto.objects.all().values()
    return JsonResponse(list(produtos), safe=False)

def listar_categorias(request):
    categorias = Categoria.objects.all().values()
    return JsonResponse(list(categorias), safe=False)

def listar_itens_estoque(request):
    itens = ItemEstoque.objects.all().values()
    return JsonResponse(list(itens), safe=False)

