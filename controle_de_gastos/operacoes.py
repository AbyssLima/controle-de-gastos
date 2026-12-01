import json

movimentacoes = []


class MovimentacaoNaoEncontradaError(Exception):
    pass


def salvar_movimentacoes():
    with open("movimentacoes.json", "w", encoding="utf-8") as arquivo:
        json.dump(movimentacoes, arquivo, indent=4, ensure_ascii=False)


def carregar_movimentacoes():
    try:
        with open("movimentacoes.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

            if isinstance(dados, list):
                movimentacoes.extend(dados)

    except FileNotFoundError:
        pass

    except json.JSONDecodeError:
        print("Erro: arquivo JSON vazio ou inválido.")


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

    novo_id = max(
        (movimentacao["id"] for movimentacao in movimentacoes),
        default=0
    ) + 1

    nova_movimentacao = {
        "id": novo_id,
        "nome": nome,
        "valor": valor,
        "categoria": categoria,
        "tipo": tipo
    }

    movimentacoes.append(nova_movimentacao)
    salvar_movimentacoes()


def editar_movimentacao(id_movimentacao, nome, valor, categoria, tipo):
    for movimentacao in movimentacoes:
        if movimentacao["id"] == id_movimentacao:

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

            movimentacao["nome"] = nome
            movimentacao["valor"] = valor
            movimentacao["categoria"] = categoria
            movimentacao["tipo"] = tipo

            salvar_movimentacoes()
            return movimentacao

    raise MovimentacaoNaoEncontradaError(
        "Movimentação não encontrada."
    )


def excluir_movimentacao(id_movimentacao):
    for movimentacao in movimentacoes:
        if movimentacao["id"] == id_movimentacao:
            movimentacoes.remove(movimentacao)
            salvar_movimentacoes()
            return movimentacao

    raise MovimentacaoNaoEncontradaError(
        "Movimentação não encontrada."
    )
