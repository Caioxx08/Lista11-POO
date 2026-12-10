import streamlit as st
from datetime import date

class Cliente:
    def __init__(self, nome, email, senha):
        nome, email, senha = nome.strip(), email.strip().lower(), senha.strip()
        if not nome or not senha: raise ValueError("Nome e senha são obrigatórios.")
        if "@" not in email or "." not in email.split("@")[-1]: raise ValueError("E-mail inválido.")
        self.nome, self.email, self.senha = nome, email, senha

class Categoria:
    def __init__(self, descricao):
        descricao=descricao.strip()
        if not descricao: raise ValueError("Descrição obrigatória.")
        self.descricao=descricao

class Produto:
    def __init__(self, descricao, estoque, preco, categoria):
        descricao=descricao.strip()
        if not descricao: raise ValueError("Descrição obrigatória.")
        if int(estoque)<0 or float(preco)<0: raise ValueError("Estoque e preço não podem ser negativos.")
        self.descricao, self.estoque, self.preco, self.categoria=descricao,int(estoque),float(preco),categoria

class VendaItem:
    def __init__(self, produto, quantidade, preco):
        if int(quantidade)<=0 or float(preco)<0: raise ValueError("Quantidade deve ser positiva e preço não negativo.")
        self.produto,self.quantidade,self.preco=produto,int(quantidade),float(preco)
    @property
    def subtotal(self): return self.quantidade*self.preco

class Venda:
    def __init__(self, cliente):
        self.cliente,self.data,self.itens=cliente,date.today(),[]

class ComercioService:
    def __init__(self):
        self.clientes,self.categorias,self.produtos,self.vendas,self.carrinhos=[],[],[],[],{}
    def cadastrar_cliente(self,nome,email,senha):
        c=Cliente(nome,email,senha)
        if any(x.email==c.email for x in self.clientes): raise ValueError("E-mail já cadastrado.")
        self.clientes.append(c); self.carrinhos[c.email]=[]; return c
    def cadastrar_categoria(self,descricao):
        c=Categoria(descricao)
        if any(x.descricao.casefold()==c.descricao.casefold() for x in self.categorias): raise ValueError("Categoria duplicada.")
        self.categorias.append(c); return c
    def cadastrar_produto(self,descricao,estoque,preco,categoria):
        cat=next((x for x in self.categorias if x.descricao==categoria),None)
        if cat is None: raise ValueError("Categoria inexistente.")
        p=Produto(descricao,estoque,preco,cat)
        if any(x.descricao.casefold()==p.descricao.casefold() for x in self.produtos): raise ValueError("Produto duplicado.")
        self.produtos.append(p); return p
    def reajustar_preco(self,descricao,percentual):
        p=next((x for x in self.produtos if x.descricao==descricao),None)
        if p is None: raise ValueError("Produto não encontrado.")
        percentual=float(percentual)
        if percentual==0 or percentual < -100: raise ValueError("Percentual inválido.")
        p.preco*=1+percentual/100
    def adicionar_carrinho(self,email,descricao,qtd):
        c=next((x for x in self.clientes if x.email==email),None)
        p=next((x for x in self.produtos if x.descricao==descricao),None)
        if c is None or p is None: raise ValueError("Cliente ou produto não encontrado.")
        qtd=int(qtd)
        if qtd<=0 or p.estoque<qtd: raise ValueError("Quantidade inválida ou estoque insuficiente.")
        existing=next((i for i in self.carrinhos[email] if i.produto is p),None)
        if existing:
            if p.estoque<existing.quantidade+qtd: raise ValueError("Estoque insuficiente para o carrinho.")
            existing.quantidade+=qtd
        else: self.carrinhos[email].append(VendaItem(p,qtd,p.preco))
    def finalizar_compra(self,email):
        carrinho=self.carrinhos.get(email,[])
        if not carrinho: raise ValueError("Carrinho vazio.")
        cliente=next((x for x in self.clientes if x.email==email),None)
        if cliente is None: raise ValueError("Cliente inexistente.")
        venda=Venda(cliente)
        for i in carrinho:
            if i.produto.estoque<i.quantidade: raise ValueError("Estoque insuficiente.")
        for i in carrinho:
            i.produto.estoque-=i.quantidade
            venda.itens.append(VendaItem(i.produto,i.quantidade,i.preco))
        self.vendas.append(venda); self.carrinhos[email]=[]; return venda

st.set_page_config(page_title="Lista 11 - Exceções",page_icon="🛒",layout="wide")
if "service" not in st.session_state: st.session_state.service=ComercioService()
s=st.session_state.service
st.title("Sistema de Comércio Eletrônico — POO Lista 11")
def action(fn):
    try: fn(); st.success("Operação concluída!")
    except (ValueError,TypeError) as e: st.error(f"Erro: {e}")
tabs=st.tabs(["Clientes","Categorias","Produtos","Carrinho","Vendas"])
with tabs[0]:
    with st.form("cliente"):
        n=st.text_input("Nome"); e=st.text_input("E-mail"); pw=st.text_input("Senha",type="password")
        submit=st.form_submit_button("Cadastrar")
    if submit: action(lambda:s.cadastrar_cliente(n,e,pw))
    st.dataframe([{"Nome":c.nome,"E-mail":c.email} for c in s.clientes],use_container_width=True)
with tabs[1]:
    with st.form("categoria"):
        d=st.text_input("Descrição"); submit=st.form_submit_button("Cadastrar categoria")
    if submit: action(lambda:s.cadastrar_categoria(d))
    st.dataframe([{"Categoria":c.descricao} for c in s.categorias],use_container_width=True)
with tabs[2]:
    if s.categorias:
        with st.form("produto"):
            d=st.text_input("Produto"); stock=st.number_input("Estoque",min_value=0,step=1)
            price=st.number_input("Preço",min_value=0.0,step=0.5); cat=st.selectbox("Categoria",[c.descricao for c in s.categorias])
            submit=st.form_submit_button("Cadastrar produto")
        if submit: action(lambda:s.cadastrar_produto(d,stock,price,cat))
    else: st.info("Cadastre uma categoria antes.")
    st.dataframe([{"Produto":p.descricao,"Estoque":p.estoque,"Preço":p.preco,"Categoria":p.categoria.descricao} for p in s.produtos],use_container_width=True)
    if s.produtos:
        selected=st.selectbox("Produto para reajuste",[p.descricao for p in s.produtos])
        percent=st.number_input("Reajuste (%)",value=5.0)
        if st.button("Reajustar"): action(lambda:s.reajustar_preco(selected,percent))
with tabs[3]:
    if s.clientes and s.produtos:
        email=st.selectbox("Cliente", [c.email for c in s.clientes])
        product=st.selectbox("Produto",[p.descricao for p in s.produtos])
        qty=st.number_input("Quantidade",min_value=1,step=1)
        if st.button("Adicionar ao carrinho"): action(lambda:s.adicionar_carrinho(email,product,qty))
        items=s.carrinhos[email]
        st.dataframe([{"Produto":i.produto.descricao,"Qtd":i.quantidade,"Subtotal":i.subtotal} for i in items])
        st.metric("Total",sum(i.subtotal for i in items))
        if st.button("Finalizar compra"): action(lambda:s.finalizar_compra(email))
    else: st.info("Cadastre cliente e produto.")
with tabs[4]:
    for idx,v in enumerate(s.vendas,1):
        st.write(f"Venda {idx} — {v.cliente.nome} — {v.data}")
        st.dataframe([{"Produto":i.produto.descricao,"Quantidade":i.quantidade,"Subtotal":i.subtotal} for i in v.itens])
