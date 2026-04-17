from django.contrib import admin
from .models import Produto, Categoria, ProdutosDescartados, ItemEstoque

# Register your models here.
admin.site.register(Produto)
admin.site.register(Categoria)
admin.site.register(ProdutosDescartados)
admin.site.register(ItemEstoque)