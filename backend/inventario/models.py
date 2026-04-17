from django.db import models

# Create your models here.
class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True, verbose_name="Nome Categoria")

    def __str__(self):
        return self.nome

class Produto(models.Model):
    nome = models.CharField(max_length=255, verbose_name="Nome Produto")
    categoria = models.ForeignKey(Categoria, max_length=200, 
                                  on_delete=models.PROTECT, # impede a categoria de ser deletada se ainda houver produto cadastrado nela
                                  verbose_name="Categoria Produto")
    qtd_minima = models.PositiveIntegerField(default=0, verbose_name="Quantidade minima estoque")

    def __str__(self):
        return self.nome
    
class ItemEstoque(models.Model):
    produto = models.ForeignKey(Produto, 
                                    on_delete=models.PROTECT, 
                                    verbose_name="Produto Relacionado" )
    qtd_atual = models.PositiveIntegerField(default=0, verbose_name="Quantidade em Estoque")
    data_validade = models.DateField()
    localizacao = models.TextField(max_length=200, null=True, blank=True, verbose_name="Localização/Prateleira")

    def __str__(self):
        return f'{self.produto.nome} - (Validade: {self.data_validade})'
    
    def add_qtd(self, valor):
        self.qtd_atual += valor

    def rm_qtd(self, valor):
        if self.qtd_atual >= valor:
            self.qtd_atual -= valor
        else:
            raise ValueError('Quantidade insuficiente em estoque!')
    
class ProdutosDescartados(models.Model):
    MOTIVO_CHOICES = [
        ('VENC', 'Produto Vencido'),
        ('AVAR', 'Avaria ou Dano Físico'),
        ('QUAL', 'Qualidade Insuficiente'),
        ('ARMA', 'Armazenamento Incorreto'),
        ('OUTR', 'Outros(observações)'),
    ]
    produto = models.ForeignKey(Produto,
                                on_delete=models.PROTECT,
                                verbose_name="Produto")
    data_validade = models.DateField(verbose_name="Validade Original")
    data_descarte = models.DateTimeField(auto_now_add=True, verbose_name="Data do Descarte")
    qtd_descartada = models.PositiveIntegerField(default=0, verbose_name="Quantidade descartada")
    motivo = models.CharField(max_length=4, choices= MOTIVO_CHOICES, default='VENC')
    observacoes = models.TextField(null=True, blank=True, verbose_name="Observações Extras")

    def __str__(self):
        return f'Descarte: {self.produto.nome} - {self.data_descarte}'
    


