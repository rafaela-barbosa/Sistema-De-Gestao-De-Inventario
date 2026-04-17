from django.urls import path
from .views import listar_produtos, listar_itens_estoque, listar_categorias

urlpatterns = [
    path('inventario/', listar_produtos),
    path('inventario/', listar_categorias),
    path('inventario/', listar_itens_estoque),
]