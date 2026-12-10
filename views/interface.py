import streamlit as st
from services import ComercioService

def executar():
    st.set_page_config(page_title="Comércio eletrônico", page_icon="🛒", layout="wide")
    if "service" not in st.session_state:
        st.session_state.service = ComercioService()
    service = st.session_state.service

    st.title("Sistema de Comércio Eletrônico")
    st.caption("POO — Lista 11 — Exceções | Organização em camadas: Model, Service e View")

    abas = st.tabs(["Clientes", "Categorias", "Produtos", "Carrinho e vendas"])

    with abas[0]:
        st.subheader("Cadastro de clientes")
        with st.form("novo_cliente"):
            nome = st.text_input("Nome")
            email = st.text_input("E-mail")
            senha = st.text_input("Senha", type="password")
            enviar = st.form_submit_button("Cadastrar cliente")
        if enviar:
            try:
                service.cadastrar_cliente(nome, email, senha)
                st.success("Cliente cadastrado.")
            except ValueError as erro:
                st.error(str(erro))

        if service.clientes:
            st.dataframe([{"Nome": c.nome, "E-mail": c.email} for c in service.clientes], use_container_width=True)
            alvo = st.selectbox("Cliente para atualizar/excluir", [c.email for c in service.clientes])
            with st.expander("Atualizar cliente"):
                with st.form("atualizar_cliente"):
                    nn = st.text_input("Novo nome")
                    ne = st.text_input("Novo e-mail")
                    ns = st.text_input("Nova senha", type="password")
                    atualizar = st.form_submit_button("Salvar alterações")
                if atualizar:
                    try:
                        service.atualizar_cliente(alvo, nn, ne, ns)
                        st.success("Cliente atualizado.")
                    except ValueError as erro: st.error(str(erro))
            if st.button("Excluir cliente"):
                try:
                    service.excluir_cliente(alvo); st.success("Cliente excluído.")
                except ValueError as erro: st.error(str(erro))

    with abas[1]:
        st.subheader("Categorias")
        with st.form("nova_categoria"):
            descricao = st.text_input("Descrição da categoria")
            enviar = st.form_submit_button("Cadastrar categoria")
        if enviar:
            try: service.cadastrar_categoria(descricao); st.success("Categoria cadastrada.")
            except ValueError as erro: st.error(str(erro))
        if service.categorias:
            st.write([c.descricao for c in service.categorias])
            alvo = st.selectbox("Categoria para excluir", [c.descricao for c in service.categorias])
            if st.button("Excluir categoria"):
                try: service.excluir_categoria(alvo); st.success("Categoria excluída.")
                except ValueError as erro: st.error(str(erro))

    with abas[2]:
        st.subheader("Produtos")
        if service.categorias:
            with st.form("novo_produto"):
                descricao = st.text_input("Descrição do produto")
                estoque = st.number_input("Estoque", min_value=0, step=1)
                preco = st.number_input("Preço", min_value=0.0, step=0.5)
                categoria = st.selectbox("Categoria", [c.descricao for c in service.categorias])
                enviar = st.form_submit_button("Cadastrar produto")
            if enviar:
                try: service.cadastrar_produto(descricao, estoque, preco, categoria); st.success("Produto cadastrado.")
                except ValueError as erro: st.error(str(erro))
        else: st.info("Cadastre uma categoria primeiro.")
        if service.produtos:
            st.dataframe([{"Produto": p.descricao, "Estoque": p.estoque, "Preço": p.preco, "Categoria": p.categoria.descricao} for p in service.produtos], use_container_width=True)
            alvo = st.selectbox("Produto para operações", [p.descricao for p in service.produtos])
            percentual = st.number_input("Percentual de reajuste", value=5.0)
            col1, col2 = st.columns(2)
            if col1.button("Reajustar preço"):
                try: service.reajustar_preco(alvo, percentual); st.success("Preço reajustado.")
                except ValueError as erro: st.error(str(erro))
            if col2.button("Excluir produto"):
                try: service.excluir_produto(alvo); st.success("Produto excluído.")
                except ValueError as erro: st.error(str(erro))

    with abas[3]:
        st.subheader("Carrinho")
        if service.clientes and service.produtos:
            cliente_email = st.selectbox("Cliente", [c.email for c in service.clientes])
            produto = st.selectbox("Produto", [p.descricao for p in service.produtos])
            quantidade = st.number_input("Quantidade", min_value=1, step=1)
            if st.button("Adicionar ao carrinho"):
                try: service.adicionar_ao_carrinho(cliente_email, produto, quantidade); st.success("Adicionado ao carrinho.")
                except ValueError as erro: st.error(str(erro))
            itens = service.carrinhos[cliente_email]
            st.dataframe([{"Produto": i.produto.descricao, "Quantidade": i.quantidade, "Preço": i.preco, "Subtotal": i.quantidade*i.preco} for i in itens], use_container_width=True)
            st.write("Total: R$ {:.2f}".format(sum(i.quantidade*i.preco for i in itens)))
            if itens:
                remover = st.selectbox("Item para remover", [i.produto.descricao for i in itens])
                if st.button("Remover item"):
                    try: service.remover_do_carrinho(cliente_email, remover); st.success("Item removido.")
                    except ValueError as erro: st.error(str(erro))
            if st.button("Finalizar compra"):
                try:
                    venda = service.finalizar_compra(cliente_email)
                    st.success(f"Compra finalizada! Total: R$ {venda.total:.2f}")
                except ValueError as erro: st.error(str(erro))
        else: st.info("Cadastre clientes e produtos para utilizar o carrinho.")
        st.subheader("Vendas realizadas")
        for numero, venda in enumerate(service.vendas, start=1):
            st.write(f"Venda {numero} — {venda.cliente.nome} — {venda.data} — Total: R$ {venda.total:.2f}")
