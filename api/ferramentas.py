"""Roteador de ferramentas vazio, pronto para a extensão da disciplina D5."""

from fastapi import APIRouter

roteador = APIRouter(prefix="/tools", tags=["ferramentas"])

# A disciplina D5 acrescentará endpoints a este roteador já incluído na API.