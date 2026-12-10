from datetime import date
from models import Cliente, Categoria, Produto, Venda, VendaItem

class ComercioService:
    def __init__(self):
        self.clientes = []
        self.categorias = []
        self.produtos = []
        self.vendas = []
        self.carrinhos = {}

    def cadastrar_cliente(self, nome, email, senha):
        cliente = Cliente(nome, email, senha)
        if any(c.email == cliente.email for c in self.clientes):
            raise ValueError("Já existe um cliente com esse e-mail.")
        self.clientes.append(cliente)
        self.carrinhos[cliente.email] = []
        return cliente

    def atualizar_cliente(self, email_atual, nome, novo_email, senha):
        cliente = self.buscar_cliente(email_atual)
        atualizado = Cliente(nome, novo_email, senha)
        if any(c is not cliente and c.email == atualizado.email for c in self.clientes):
            raise ValueError("Outro cliente já utiliza esse e-mail.")
        carrinho = self.carrinhos.pop(cliente.email, [])
        cliente.nome, cliente.email, cliente.senha = atualizado.nome, atualizado.email, atualizado.senha
        self.carrinhos[cliente.email] = carrinho
        return cliente

    def excluir_cliente(self, email):
        cliente = self.buscar_cliente(email)
        if self.carrinhos.get(email) or any(v.cliente is cliente for v in self.vendas):
            raise ValueError("Não é possível excluir cliente com carrinho ou vendas cadastradas.")
        self.clientes.remove(cliente)
        self.carrinhos.pop(email, None)

    def cadastrar_categoria(self, descricao):
        categoria = Categoria(descricao)
        if any(c.descricao.casefold() == categoria.descricao.casefold() for c in self.categorias):
            raise ValueError("Já existe uma categoria com essa descrição.")
        self.categorias.append(categoria)
        return categoria

    def excluir_categoria(self, descricao):
        categoria = self.buscar_categoria(descricao)
        if any(p.categoria is categoria for p in self.produtos):
            raise ValueError("Não é possível excluir categoria que possui produtos.")
        self.categorias.remove(categoria)

    def cadastrar_produto(self, descricao, estoque, preco, categoria_descricao):
        categoria = self.buscar_categoria(categoria_descricao)
        produto = Produto(descricao, estoque, preco, categoria)
        if any(p.descricao.casefold() == produto.descricao.casefold() for p in self.produtos):
            raise ValueError("Já existe um produto com essa descrição.")
        self.produtos.append(produto)
        return produto

    def excluir_produto(self, descricao):
        produto = self.buscar_produto(descricao)
        no_carrinho = any(any(i.produto is produto for i in itens) for itens in self.carrinhos.values())
        vendido = any(any(i.produto is produto for i in v.itens) for v in self.vendas)
        if no_carrinho or vendido:
            raise ValueError("Não é possível excluir produto incluído em carrinho ou já vendido.")
        self.produtos.remove(produto)

    def reajustar_preco(self, descricao, percentual):
        produto = self.buscar_produto(descricao)
        percentual = float(percentual)
        if percentual == 0:
            raise ValueError("O percentual de reajuste não pode ser zero.")
        if percentual < -100:
            raise ValueError("O reajuste não pode reduzir o preço abaixo de zero.")
        produto.preco *= 1 + percentual / 100

    def adicionar_ao_carrinho(self, email, descricao, quantidade):
        self.buscar_cliente(email)
        produto = self.buscar_produto(descricao)
        quantidade = int(quantidade)
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")
        itens = self.carrinhos[email]
        atual = next((i for i in itens if i.produto is produto), None)
        reservado = atual.quantidade if atual else 0
        if produto.estoque < reservado + quantidade:
            raise ValueError("Estoque insuficiente para essa quantidade.")
        if atual:
            atual.quantidade += quantidade
        else:
            itens.append(VendaItem(produto, quantidade, produto.preco))

    def remover_do_carrinho(self, email, descricao):
        self.buscar_cliente(email)
        itens = self.carrinhos[email]
        item = next((i for i in itens if i.produto.descricao == descricao), None)
        if item is None:
            raise ValueError("Produto não encontrado no carrinho.")
        itens.remove(item)

    def finalizar_compra(self, email):
        cliente = self.buscar_cliente(email)
        itens = self.carrinhos[email]
        if not itens:
            raise ValueError("O carrinho está vazio.")
        venda = Venda(cliente, date.today())
        for item in itens:
            if item.produto.estoque < item.quantidade:
                raise ValueError(f"Estoque insuficiente para {item.produto.descricao}.")
        for item in itens:
            item.produto.estoque -= item.quantidade
            venda.adicionar_item(VendaItem(item.produto, item.quantidade, item.preco))
        self.vendas.append(venda)
        self.carrinhos[email] = []
        return venda

    def buscar_cliente(self, email):
        cliente = next((c for c in self.clientes if c.email == email.strip().lower()), None)
        if cliente is None:
            raise ValueError("Cliente não encontrado.")
        return cliente

    def buscar_categoria(self, descricao):
        categoria = next((c for c in self.categorias if c.descricao == descricao), None)
        if categoria is None:
            raise ValueError("Categoria não encontrada.")
        return categoria

    def buscar_produto(self, descricao):
        produto = next((p for p in self.produtos if p.descricao == descricao), None)
        if produto is None:
            raise ValueError("Produto não encontrado.")
        return produto
