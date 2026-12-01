from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from controle_de_gastos.operacoes import (
    adicionar_movimentacao,
    editar_movimentacao,
    excluir_movimentacao,
    carregar_movimentacoes,
    movimentacoes,
    MovimentacaoNaoEncontradaError
)

app = FastAPI()

carregar_movimentacoes()


class Movimentacao(BaseModel):
    nome: str
    valor: float
    categoria: str
    tipo: str


@app.get("/")
def inicio():
    return {"mensagem": "Controle Financeiro API funcionando!"}


@app.get("/movimentacoes")
def listar_movimentacoes():
    return {"movimentacoes": movimentacoes}


@app.post("/movimentacoes")
def adicionar_movimentacao_api(movimentacao: Movimentacao):
    try:
        adicionar_movimentacao(
            movimentacao.nome,
            movimentacao.valor,
            movimentacao.categoria,
            movimentacao.tipo
        )

        return {
            "mensagem": "Movimentação cadastrada com sucesso!",
            "movimentacao": movimentacoes[-1]
        }

    except ValueError as erro:
        raise HTTPException(status_code=400, detail=str(erro))


@app.put("/movimentacoes/{id_movimentacao}")
def editar_movimentacao_api(
    id_movimentacao: int,
    movimentacao: Movimentacao
):
    try:
        movimentacao_atualizada = editar_movimentacao(
            id_movimentacao,
            movimentacao.nome,
            movimentacao.valor,
            movimentacao.categoria,
            movimentacao.tipo
        )

        return {
            "mensagem": "Movimentação atualizada com sucesso!",
            "movimentacao": movimentacao_atualizada
        }

    except MovimentacaoNaoEncontradaError as erro:
        raise HTTPException(status_code=404, detail=str(erro))

    except ValueError as erro:
        raise HTTPException(status_code=400, detail=str(erro))


@app.delete("/movimentacoes/{id_movimentacao}")
def excluir_movimentacao_api(id_movimentacao: int):
    try:
        movimentacao_excluida = excluir_movimentacao(id_movimentacao)

        return {
            "mensagem": "Movimentação excluída com sucesso!",
            "movimentacao": movimentacao_excluida
        }

    except MovimentacaoNaoEncontradaError as erro:
        raise HTTPException(status_code=404, detail=str(erro))
