import os

# Definição da estrutura de pastas
folders = [
    'data/raw',
    'data/processed',
    'notebooks',
    'src'
]

# Definição dos arquivos e seus conteúdos iniciais
files = {
    '.env': "GOOGLE_API_KEY=SUA_CHAVE_AQUI\n",
    '.gitignore': "data/\n.env\n__pycache__/\n*.ipynb_checkpoints/\n",
    'requirements.txt': "pandas\nnumpy\nmatplotlib\nseaborn\npydantic\ngoogle-generativeai\npython-dotenv\n",
    
    'src/models.py': '''from pydantic import BaseModel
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
''',

    'src/prompts.py': '''SYSTEM_PROMPT = """
### ROLE
Você é o "Assistente Inteligente de Reposição", especialista em supply chain para varejo autônomo.

### TAREFA
Analise as anomalias e dados fornecidos. Decida se a quantidade sugerida deve ser mantida, aumentada ou diminuída.
Gere a saída rigorosamente no formato JSON compatível com o schema Pydantic.

### REGRAS
1. Justifique toda alteração baseada em dados.
2. Na dúvida, seja conservador e reduza o nível de confiança.
3. Use o contexto de feriados e perfil de loja.
"""
''',

    'src/database.py': '''import pandas as pd
import os

def load_favorita_data(base_path="data/raw"):
    stores = pd.read_csv(os.path.join(base_path, "stores.csv"))
    items = pd.read_csv(os.path.join(base_path, "items.csv"))
    holidays = pd.read_csv(os.path.join(base_path, "holidays_events.csv"))
    return stores, items, holidays
''',

    'main.py': '''import os
from dotenv import load_dotenv
from src.database import load_favorita_data

load_dotenv()

def main():
    print("Iniciando Assistente de Reposição...")
    # Fluxo principal será implementado após a EDA
    pass

if __name__ == "__main__":
    main()
'''
}

# Criando pastas
for folder in folders:
    os.makedirs(folder, exist_ok=True)
    print(f"Pasta criada: {folder}")

# Criando arquivos
for file_path, content in files.items():
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Arquivo criado: {file_path}")

# Criando o Notebook de EDA estruturado
notebook_content = '''{
 "cells": [
  { "cell_type": "markdown", "metadata": {}, "source": ["# 01. EDA - Data Understanding\\n", "Este notebook documenta a análise exploratória de dados para o projeto de MBA."] },
  { "cell_type": "markdown", "metadata": {}, "source": ["## 1. Objetivo da Análise\\n", "Identificar a loja e os SKUs ideais para o MVP."] },
  { "cell_type": "code", "execution_count": null, "metadata": {}, "outputs": [], "source": [
    "import pandas as pd\\n",
    "import os\\n",
    "DATA_PATH = '../data/raw/'\\n",
    "df_stores = pd.read_csv(os.path.join(DATA_PATH, 'stores.csv'))\\n",
    "print('Datasets carregados!')"
  ] }
 ],
 "metadata": { "kernelspec": { "display_name": "Python 3", "language": "python", "name": "python3" } },
 "nbformat": 4, "nbformat_minor": 4
}'''

with open('notebooks/01_eda_data_understanding.ipynb', 'w', encoding='utf-8') as f:
    f.write(notebook_content)

print("\\n✅ Estrutura completa criada com sucesso!")
print("👉 Agora, mova seus arquivos CSV para a pasta: data/raw/")