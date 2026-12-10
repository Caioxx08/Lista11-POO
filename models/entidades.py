from datetime import date

class Cliente:
    def __init__(self, nome, email, senha):
        self.nome = nome.strip()
        self.email = email.strip().lower()
        self.senha = senha.strip()
        if not self.nome or not self.email or not self.senha:
            raise ValueError("Nome, e-mail e senha são obrigatórios.")
        if "@" not in self.email:
            raise ValueError("Informe um e-mail válido.")

class Categoria:
    def __init__(self, descricao):
        self.descricao = descricao.strip()
        if not self.descricao:
            raise ValueError("A descrição da categoria é obrigatória.")

class Produto:
    def __init__(self, descricao, estoque, preco, categoria):
        self.descricao = descricao.strip()
        self.estoque = int(estoque)
        self.preco = float(preco)
        self.categoria = categoria
        if not self.descricao:
            raise ValueError("A descrição do produto é obrigatória.")
        if self.estoque < 0:
            raise ValueError("O estoque não pode ser negativo.")
        if self.preco < 0:
            raise ValueError("O preço não pode ser negativo.")

class VendaItem:
    def __init__(self, produto, quantidade, preco):
        self.produto = produto
        self.quantidade = int(quantidade)
        self.preco = float(preco)
        if self.quantidade < 0:
            raise ValueError("A quantidade não pode ser negativa.")
        if self.preco < 0:
            raise ValueError("O preço do item não pode ser negativo.")

class Venda:
    def __init__(self, cliente, data=None):
        self.cliente = cliente
        self.data = data or date.today()
        self.itens = []
        if self.data > date.today():
            raise ValueError("A data da venda não pode estar no futuro.")

    @property
    def total(self):
        return sum(item.quantidade * item.preco for item in self.itens)
