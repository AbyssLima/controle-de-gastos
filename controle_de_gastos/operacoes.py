import json

movimentacoes = []


def salvar_movimentacoes():
    with open("movimentacoes.json", "w") as arquivo:
        json.dump(movimentacoes, arquivo, indent=4)


def adicionar_movimentacao(nome, valor, categoria, tipo):
    nome = nome.strip()
    categoria = categoria.strip().lower()
    tipo = tipo.strip().lower()

    if not nome:
        raise ValueError("O nome não pode ficar vazio.")

    if valor <= 0:
        raise ValueError("O valor deve ser maior que zero.")

    if not categoria:
        raise ValueError("A categoria não pode ficar vazia.")

    if tipo not in ["despesa", "receita"]:
        raise ValueError("Tipo inválido.")

    movimentacoes.append([nome, valor, categoria, tipo])
    salvar_movimentacoes()