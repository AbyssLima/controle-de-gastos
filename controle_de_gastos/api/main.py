
from fastapi import FastAPI
from pydantic import BaseModel

from controle_de_gastos.operacoes import (
    adicionar_movimentacao,
    movimentacoes
)

app = FastAPI()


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
    adicionar_movimentacao(
        movimentacao.nome,
        movimentacao.valor,
        movimentacao.categoria,
        movimentacao.tipo
    )

    return {"mensagem": "Movimentação cadastrada com sucesso!"}
