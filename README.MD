# Controle Financeiro Pessoal

Projeto desenvolvido em Python com o objetivo de praticar lógica de programação, desenvolver habilidades em desenvolvimento de software e construir uma aplicação de controle financeiro.

## Sobre o projeto

O Controle Financeiro Pessoal é um projeto em desenvolvimento que começou como uma aplicação de terminal (CLI) e evoluiu para uma aplicação com API utilizando FastAPI.

O sistema permite cadastrar e gerenciar movimentações financeiras, como receitas e despesas, além de consultar informações e resumos financeiros.

O projeto faz parte do meu portfólio de programação e tem como objetivo demonstrar minha evolução prática com Python e desenvolvimento de aplicações.

## Funcionalidades

### Aplicação CLI

- Adicionar movimentações financeiras.
- Listar movimentações cadastradas.
- Editar movimentações existentes.
- Excluir movimentações.
- Consultar resumo financeiro.
- Calcular receitas, despesas e saldo.
- Agrupar despesas por categoria.
- Validar campos, valores e tipos de movimentação.
- Salvar movimentações em arquivos JSON.
- Carregar movimentações automaticamente ao iniciar o programa.
- Tratar arquivos JSON vazios ou com conteúdo inválido.

### API

- Cadastrar movimentações financeiras por requisições HTTP.
- Consultar movimentações cadastradas.
- Editar movimentações existentes pelo ID.
- Excluir movimentações pelo ID.
- Validar os dados recebidos utilizando Pydantic.
- Salvar movimentações em arquivos JSON.
- Carregar movimentações automaticamente ao iniciar a API.

## Armazenamento de dados

As movimentações financeiras são armazenadas localmente em um arquivo JSON (`movimentacoes.json`).

Esse arquivo é criado e utilizado localmente pela aplicação e não é enviado ao repositório Git, evitando versionar dados financeiros pessoais.

## Tecnologias utilizadas

- Python
- FastAPI
- Uvicorn
- Pydantic
- Pytest
- HTTPX
- JSON
- Git e GitHub

## Estrutura do projeto

```text
Portifolio_Python/
│
├── controle_de_gastos/
│   ├── main.py
│   ├── operacoes.py
│   │
│   └── api/
│       ├── main.py
│       └── __init__.py
│
├── tests/
│   └── test_operacoes.py
│
├── .gitignore
├── README.MD
└── requirements.txt
```

## Instalação e configuração

### 1. Clonar o repositório

```bash
git clone https://github.com/AbyssLima/controle-de-gastos.git
```

### 2. Entrar na pasta do projeto

```bash
cd controle-de-gastos
```

### 3. Criar um ambiente virtual

```bash
python -m venv .venv
```

### 4. Ativar o ambiente virtual

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

## Como executar

### Aplicação CLI

Na raiz do projeto, execute:

```bash
python -m controle_de_gastos.main
```

### API

Na raiz do projeto, execute:

```bash
python -m uvicorn controle_de_gastos.api.main:app --reload
```

A API ficará disponível em:

```text
http://127.0.0.1:8000
```

A documentação interativa dos endpoints pode ser acessada em:

```text
http://127.0.0.1:8000/docs
```

## Testes automatizados

O projeto utiliza Pytest para verificar o funcionamento das operações e suas validações.

Para executar os testes, utilize:

```bash
python -m pytest -v
```

Os testes atuais cobrem operações de cadastro, edição e exclusão de movimentações, incluindo cenários de dados inválidos e registros inexistentes.