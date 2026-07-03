from pydantic import BaseModel
from typing import Literal

class Recomendacao(BaseModel):
    sku_id: str
    produto_nome: str
    categoria: str
    estoque_atual: int
    quantidade_recomendada: int
    prioridade: Literal["Baixa", "Media", "Alta", "Critica"]
    justificativa: str
    risco_identificado: str
    nivel_confianca: float
    acao_recommended: Literal["Repor", "Aguardar", "Reduzir Pedido", "Monitorar"]
