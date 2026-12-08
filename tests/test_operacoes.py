import pytest
from controle_de_gastos import operacoes


# PREPARAÇÃO DO AMBIENTE DE TESTES

@pytest.fixture
def movimentacoes_isoladas(monkeypatch):
    lista_teste = []

    monkeypatch.setattr(
        operacoes,
        "movimentacoes",
        lista_teste
    )

    monkeypatch.setattr(
        operacoes,
        "salvar_movimentacoes",
        lambda: None
    )

    return lista_teste


# TESTES DE CADASTRO

def test_adicionar_movimentacao(movimentacoes_isoladas):
    operacoes.adicionar_movimentacao(
        "Salário",
        3000,
        "Trabalho",
        "Receita"
    )

    assert len(movimentacoes_isoladas) == 1
    assert movimentacoes_isoladas[0]["nome"] == "Salário"
    assert movimentacoes_isoladas[0]["valor"] == 3000
    assert movimentacoes_isoladas[0]["categoria"] == "trabalho"
    assert movimentacoes_isoladas[0]["tipo"] == "receita"


def test_nome_vazio(movimentacoes_isoladas):
    with pytest.raises(ValueError, match="O nome não pode ficar vazio"):
        operacoes.adicionar_movimentacao(
            "",
            3000,
            "trabalho",
            "receita"
        )


def test_valor_zero(movimentacoes_isoladas):
    with pytest.raises(ValueError, match="O valor deve ser maior que zero"):
        operacoes.adicionar_movimentacao(
            "Mercado",
            0,
            "alimentação",
            "despesa"
        )


def test_valor_negativo(movimentacoes_isoladas):
    with pytest.raises(ValueError):
        operacoes.adicionar_movimentacao(
            "Mercado",
            -100,
            "alimentação",
            "despesa"
        )


def test_categoria_vazia(movimentacoes_isoladas):
    with pytest.raises(ValueError, match="A categoria não pode ficar vazia"):
        operacoes.adicionar_movimentacao(
            "Mercado",
            150,
            "",
            "despesa"
        )


def test_tipo_invalido(movimentacoes_isoladas):
    with pytest.raises(ValueError, match="Tipo inválido"):
        operacoes.adicionar_movimentacao(
            "Mercado",
            150,
            "alimentação",
            "transferência"
        )


# TESTES DE EDIÇÃO

def test_editar_movimentacao(movimentacoes_isoladas):
    movimentacoes_isoladas.append({
        "id": 1,
        "nome": "Salário",
        "valor": 3000,
        "categoria": "trabalho",
        "tipo": "receita"
    })

    resultado = operacoes.editar_movimentacao(
        1,
        "Salário atualizado",
        3500,
        "trabalho",
        "receita"
    )

    assert resultado["nome"] == "Salário atualizado"
    assert resultado["valor"] == 3500


def test_editar_movimentacao_inexistente(movimentacoes_isoladas):
    with pytest.raises(operacoes.MovimentacaoNaoEncontradaError):
        operacoes.editar_movimentacao(
            999,
            "Salário",
            3000,
            "trabalho",
            "receita"
        )


# TESTES DE EXCLUSÃO

def test_excluir_movimentacao(movimentacoes_isoladas):
    movimentacoes_isoladas.append({
        "id": 1,
        "nome": "Mercado",
        "valor": 150,
        "categoria": "alimentação",
        "tipo": "despesa"
    })

    resultado = operacoes.excluir_movimentacao(1)

    assert resultado["nome"] == "Mercado"
    assert len(movimentacoes_isoladas) == 0


def test_excluir_movimentacao_inexistente(movimentacoes_isoladas):
    with pytest.raises(operacoes.MovimentacaoNaoEncontradaError):
        operacoes.excluir_movimentacao(999)
