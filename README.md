# Lista 11 – POO – Exceções

Sistema de comércio eletrônico desenvolvido em Python com Streamlit e organizado em camadas.

## Estrutura
- `models/`: entidades encapsuladas e validações dos dados.
- `services/`: regras de negócio e operações, incluindo validações de duplicidade, exclusão, estoque, carrinho e reajuste.
- `views/`: interface Streamlit e tratamento das exceções apresentadas ao usuário.
- `tests/`: testes automatizados das validações das entidades e das regras da camada Service.
- `app.py`: ponto de entrada da aplicação.

## Executar a aplicação
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Executar os testes
Na raiz do projeto, execute:
```bash
python -m unittest discover -s tests -v
```

Os dados ficam em memória durante a sessão da aplicação.
