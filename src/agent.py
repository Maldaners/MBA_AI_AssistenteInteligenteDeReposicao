import os
import json
from groq import Groq
from dotenv import load_dotenv
from src.models import Recomendacao

basedir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
load_dotenv(os.path.join(basedir, '.env'))

class ReposicaoAgent:
    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY não encontrada.")
        self.client = Groq(api_key=api_key)
        self.model = "llama-3.3-70b-versatile"

    def analisar_produto(self, dados_produto, contexto_loja):
        # Prompt ultra-específico para evitar erros de validação
        prompt = f"""
        Você é um Especialista em Logística. 
        Analise o SKU {dados_produto['item_nbr']} da categoria {dados_produto['family']}.
        
        DADOS: Estoque {dados_produto['estoque_atual']:.1f}, Venda média {dados_produto['media_vendas_7d']:.1f}, Gatilhos {dados_produto['gatilhos']}.
        
        REGRAS OBRIGATÓRIAS PARA O JSON:
        1. "prioridade": Deve ser exatamente "Baixa", "Media", "Alta" ou "Critica".
        2. "acao_recommended": Deve ser EXATAMENTE uma destas: "Repor", "Aguardar", "Reduzir Pedido" ou "Monitorar". NÃO adicione outras palavras.
        
        RETORNE APENAS O JSON ABAIXO:
        {{
            "sku_id": "{dados_produto['item_nbr']}",
            "produto_nome": "Produto {dados_produto['item_nbr']}",
            "categoria": "{dados_produto['family']}",
            "estoque_atual": {int(dados_produto['estoque_atual'])},
            "quantidade_recomendada": 20,
            "prioridade": "Critica",
            "justificativa": "Estoque zerado com risco de ruptura.",
            "risco_identificado": "Ruptura de estoque",
            "nivel_confianca": 0.98,
            "acao_recommended": "Repor"
        }}
        """

        try:
            chat_completion = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.model,
                response_format={"type": "json_object"}
            )
            
            resposta = chat_completion.choices[0].message.content
            # Validação e limpeza automática se a IA errar
            return Recomendacao.model_validate_json(resposta)
        except Exception as e:
            # Se a IA ainda assim errar a palavra, este log te avisará
            print(f"❌ Erro de validação no SKU {dados_produto['item_nbr']}: {e}")
            return None