# Controle Financeiro Pessoal

Projeto desenvolvido em Python com o objetivo de praticar lógica de programação, desenvolver habilidades em desenvolvimento de software e construir uma aplicação de controle financeiro.

## Sobre o projeto

O Controle Financeiro Pessoal é um projeto em desenvolvimento que começou como uma aplicação de terminal (CLI) e está evoluindo para uma aplicação com API utilizando FastAPI.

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

- Criar movimentações financeiras por requisições HTTP.
- Consultar movimentações cadastradas.
- Validar os dados recebidos utilizando Pydantic.
- Disponibilizar documentação interativa da API com Swagger UI.

## Tecnologias utilizadas

- Python 3
- FastAPI
- Pydantic
- Uvicorn
- JSON
- Git
- GitHub

## Estrutura do projeto

```text
Portifolio_Python/
│
├── controle_de_gastos/
│   ├── main.py
│   ├── operacoes.py
│   │
│   └── api/
│       ├── __init__.py
│       └── main.py
│
├── .gitignore
└── README.md
```

## Como executar

### Aplicação CLI

1. Clone este repositório.
2. Certifique-se de ter o Python instalado.
3. Abra o terminal na pasta principal do projeto.
4. Execute:

```bash
python controle_de_gastos/main.py
```

O arquivo `movimentacoes.json` será criado automaticamente na primeira gravação. Os dados ficam armazenados localmente e são carregados quando o programa é iniciado novamente.

### API

1. Instale as dependências:

```bash
python -m pip install fastapi uvicorn
```

2. Abra o terminal na pasta principal do projeto.
3. Inicie o servidor:

```bash
python -m uvicorn controle_de_gastos.api.main:app --reload
```

4. Acesse a documentação interativa:

```text
http://127.0.0.1:8000/docs
```

### Endpoints disponíveis

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/` | Verificar se a API está funcionando |
| GET | `/movimentacoes` | Consultar movimentações |
| POST | `/movimentacoes` | Cadastrar uma movimentação |

## Próximas melhorias

- Implementar edição e exclusão de movimentações pela API.
- Aprimorar o tratamento de erros e as validações.
- Implementar persistência de dados adequada à API.
- Migrar o armazenamento para um banco de dados.
- Desenvolver uma interface web.
- Implementar autenticação e testes automatizados.

## Status do projeto

Em desenvolvimento.

Este projeto será atualizado gradualmente conforme meu aprendizado e a implementação de novas funcionalidades.
