# Lista 11 – POO – Exceções

Sistema de comércio eletrônico desenvolvido em Python com Streamlit e organizado em camadas.

## Estrutura
- `models/`: entidades e validações dos dados (Cliente, Categoria, Produto, Venda e VendaItem).
- `services/`: regras de negócio e operações, incluindo validações de duplicidade, exclusão, estoque, carrinho e reajuste.
- `views/`: interface Streamlit e tratamento das exceções apresentadas ao usuário.
- `app.py`: ponto de entrada da aplicação.

## Executar no Ubuntu/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Os dados ficam em memória durante a sessão da aplicação.
