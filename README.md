# Jandui CRM

CRM web feito com Django, desenvolvido como projeto de estudo de back-end. Está em construção.

## Funcionalidades

- Cadastro, login e logout de usuários
- Listagem de produtos em cards
- Cadastro, edição e remoção de produtos
- Upload de foto dos produtos

## Tecnologias

- Python 3.12
- Django 6.1
- SQLite
- Pillow
- Bootstrap 5.3

## Como rodar

1. Clone o repositório e entre na pasta:

   ```bash
   git clone https://github.com/Janduijr/CRM/tree/main
   cd NOME_DA_PASTA
   ```

2. Crie e ative o ambiente virtual:

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # Linux e macOS
   ```

3. Instale as dependências:

   ```bash
   pip install -r requeriments.txt
   ```

4. Crie o banco de dados e inicie o servidor:

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

5. Acesse http://127.0.0.1:8000/
