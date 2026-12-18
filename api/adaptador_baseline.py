"""Linha de base simples do AMS, adaptada ao contrato da API do curso."""

from __future__ import annotations


def decidir(texto: str, prioridade: int = 3) -> dict:
    """Retorna uma recomendação determinística baseada na prioridade recebida."""
    if prioridade <= 2:
        recomendacao = "avaliar a ordem de serviço imediatamente"
    elif prioridade == 3:
        recomendacao = "agendar a ordem de serviço nesta semana"
    else:
        recomendacao = "manter em observação para a próxima janela"

    return {
        "decisao": recomendacao,
        "fonte": "linha de base AMS por prioridade",
    }