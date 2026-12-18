# -*- coding: utf-8 -*-
"""API do AMS com rota de decisão e diagnóstico do banco."""

from __future__ import annotations

import os

import psycopg
from fastapi import FastAPI
from pydantic import BaseModel

from .adaptador_baseline import decidir
from .ferramentas import roteador

app = FastAPI(title="AMS — Linha de base como serviço")
app.include_router(roteador)


class Caso(BaseModel):
    texto: str
    prioridade: int = 3


class Decisao(BaseModel):
    decisao: str
    fonte: str


def conexao():
    """Abre uma conexão curta usando o hostname do serviço do banco."""
    url = os.environ.get("BANCO_URL")
    if not url:
        raise RuntimeError("BANCO_URL não foi definida")
    return psycopg.connect(url, connect_timeout=2)


@app.get("/health")
def saude() -> dict:
    """Informa a disponibilidade da API e do banco sem propagar exceções."""
    estado = {"api": "ok"}
    try:
        with conexao() as banco:
            banco.execute("SELECT 1")
        estado["banco"] = "ok"
    except Exception:  # noqa: BLE001 — a rota traduz falhas em estado observável
        estado["banco"] = "falhou"
    pronto = all(valor == "ok" for valor in estado.values())
    return {"pronto": pronto, "detalhe": estado}


@app.post("/decidir", response_model=Decisao)
def rota_decidir(caso: Caso) -> Decisao:
    resultado = decidir(caso.texto, caso.prioridade)
    return Decisao(**resultado)