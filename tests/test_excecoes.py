import unittest
from datetime import date, timedelta

from models import Cliente, Categoria, Produto, Venda, VendaItem
from services import ComercioService


class TestEntidades(unittest.TestCase):
    def setUp(self):
        self.cliente = Cliente("Ana", "ana@email.com", "123")
        self.categoria = Categoria("Livros")
        self.produto = Produto("Livro A", 5, 20, self.categoria)

    def test_cliente_rejeita_campos_vazios(self):
        with self.assertRaises(ValueError):
            Cliente("", "ana@email.com", "123")
        with self.assertRaises(ValueError):
            Cliente("Ana", "", "123")
        with self.assertRaises(ValueError):
            Cliente("Ana", "ana@email.com", "")

    def test_categoria_rejeita_descricao_vazia(self):
        with self.assertRaises(ValueError):
            Categoria(" ")

    def test_produto_rejeita_dados_invalidos(self):
        with self.assertRaises(ValueError):
            Produto("", 1, 10, self.categoria)
        with self.assertRaises(ValueError):
            Produto("Livro", -1, 10, self.categoria)
        with self.assertRaises(ValueError):
            Produto("Livro", 1, -10, self.categoria)

    def test_venda_rejeita_data_futura(self):
        with self.assertRaises(ValueError):
            Venda(self.cliente, date.today() + timedelta(days=1))

    def test_item_rejeita_valores_negativos(self):
        with self.assertRaises(ValueError):
            VendaItem(self.produto, -1, 10)
        with self.assertRaises(ValueError):
            VendaItem(self.produto, 1, -10)

    def test_atributos_encapsulados_e_validadores_em_setters(self):
        with self.assertRaises(ValueError):
            self.produto.estoque = -2
        with self.assertRaises(ValueError):
            self.cliente.nome = " "
        self.assertFalse(hasattr(self.produto, "__estoque"))


class TestRegrasService(unittest.TestCase):
    def setUp(self):
        self.service = ComercioService()
        self.cliente = self.service.cadastrar_cliente("Ana", "ana@email.com", "123")
        self.categoria = self.service.cadastrar_categoria("Livros")
        self.produto = self.service.cadastrar_produto("Livro A", 5, 20, "Livros")

    def test_email_duplicado_no_cadastro_e_atualizacao(self):
        with self.assertRaises(ValueError):
            self.service.cadastrar_cliente("Outra", "ANA@email.com", "123")
        outro = self.service.cadastrar_cliente("Bia", "bia@email.com", "123")
        with self.assertRaises(ValueError):
            self.service.atualizar_cliente(outro.email, "Bia", "ana@email.com", "123")

    def test_categoria_e_produto_duplicados(self):
        with self.assertRaises(ValueError):
            self.service.cadastrar_categoria("livros")
        with self.assertRaises(ValueError):
            self.service.cadastrar_produto("livro a", 1, 10, "Livros")

    def test_nao_exclui_categoria_com_produtos(self):
        with self.assertRaises(ValueError):
            self.service.excluir_categoria("Livros")

    def test_nao_exclui_produto_no_carrinho(self):
        self.service.adicionar_ao_carrinho(self.cliente.email, "Livro A", 1)
        with self.assertRaises(ValueError):
            self.service.excluir_produto("Livro A")

    def test_nao_exclui_cliente_com_carrinho_ou_venda(self):
        self.service.adicionar_ao_carrinho(self.cliente.email, "Livro A", 1)
        with self.assertRaises(ValueError):
            self.service.excluir_cliente(self.cliente.email)
        self.service.finalizar_compra(self.cliente.email)
        with self.assertRaises(ValueError):
            self.service.excluir_cliente(self.cliente.email)

    def test_estoque_e_reajuste_zero(self):
        with self.assertRaises(ValueError):
            self.service.adicionar_ao_carrinho(self.cliente.email, "Livro A", 6)
        with self.assertRaises(ValueError):
            self.service.reajustar_preco("Livro A", 0)

    def test_finalizar_compra_atualiza_estoque_e_total(self):
        self.service.adicionar_ao_carrinho(self.cliente.email, "Livro A", 2)
        venda = self.service.finalizar_compra(self.cliente.email)
        self.assertEqual(venda.total, 40)
        self.assertEqual(self.produto.estoque, 3)
        self.assertEqual(len(self.service.carrinhos[self.cliente.email]), 0)


if __name__ == "__main__":
    unittest.main()
