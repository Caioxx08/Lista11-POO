from datetime import date


class Cliente:
    def __init__(self, nome, email, senha):
        self.nome = nome
        self.email = email
        self.senha = senha

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        valor = str(valor).strip()
        if not valor:
            raise ValueError("O nome do cliente é obrigatório.")
        self.__nome = valor

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, valor):
        valor = str(valor).strip().lower()
        if not valor or "@" not in valor or "." not in valor.split("@")[-1]:
            raise ValueError("Informe um e-mail válido.")
        self.__email = valor

    @property
    def senha(self):
        return self.__senha

    @senha.setter
    def senha(self, valor):
        valor = str(valor).strip()
        if not valor:
            raise ValueError("A senha do cliente é obrigatória.")
        self.__senha = valor


class Categoria:
    def __init__(self, descricao):
        self.__descricao = descricao

    @property
    def descricao(self):
        return self.__descricao

    @descricao.setter
    def descricao(self, valor):
        valor = str(valor).strip()
        if not valor:
            raise ValueError("A descrição da categoria é obrigatória.")
        self.__descricao = valor


class Produto:
    def __init__(self, descricao, estoque, preco, categoria):
        self.__descricao = ""
        self.descricao = descricao
        self.estoque = estoque
        self.preco = preco
        self.__categoria = categoria

    @property
    def descricao(self):
        return self.__descricao

    @descricao.setter
    def descricao(self, valor):
        valor = str(valor).strip()
        if not valor:
            raise ValueError("A descrição do produto é obrigatória.")
        self.__descricao = valor

    @property
    def estoque(self):
        return self.__estoque

    @estoque.setter
    def estoque(self, valor):
        try:
            valor = int(valor)
        except (TypeError, ValueError):
            raise ValueError("O estoque deve ser um número inteiro.")
        if valor < 0:
            raise ValueError("O estoque não pode ser negativo.")
        self.__estoque = valor

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, valor):
        try:
            valor = float(valor)
        except (TypeError, ValueError):
            raise ValueError("O preço deve ser numérico.")
        if valor < 0:
            raise ValueError("O preço não pode ser negativo.")
        self.__preco = valor

    @property
    def categoria(self):
        return self.__categoria


class VendaItem:
    def __init__(self, produto, quantidade, preco):
        self.__produto = produto
        self.quantidade = quantidade
        self.preco = preco

    @property
    def produto(self):
        return self.__produto

    @property
    def quantidade(self):
        return self.__quantidade

    @quantidade.setter
    def quantidade(self, valor):
        try:
            valor = int(valor)
        except (TypeError, ValueError):
            raise ValueError("A quantidade deve ser um número inteiro.")
        if valor < 0:
            raise ValueError("A quantidade não pode ser negativa.")
        self.__quantidade = valor

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, valor):
        try:
            valor = float(valor)
        except (TypeError, ValueError):
            raise ValueError("O preço do item deve ser numérico.")
        if valor < 0:
            raise ValueError("O preço do item não pode ser negativo.")
        self.__preco = valor


class Venda:
    def __init__(self, cliente, data=None):
        self.__cliente = cliente
        self.__data = data or date.today()
        self.__itens = []
        if self.__data > date.today():
            raise ValueError("A data da venda não pode estar no futuro.")

    @property
    def cliente(self):
        return self.__cliente

    @property
    def data(self):
        return self.__data

    @property
    def itens(self):
        # Retorna uma cópia para impedir alterações externas na coleção interna.
        return tuple(self.__itens)

    def adicionar_item(self, item):
        if not isinstance(item, VendaItem):
            raise ValueError("A venda aceita somente itens do tipo VendaItem.")
        self.__itens.append(item)

    @property
    def total(self):
        return sum(item.quantidade * item.preco for item in self.__itens)
