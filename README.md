# Assistente Inteligente de Reposição para Varejo Autônomo 🛒🤖

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![AI](https://img.shields.io/badge/AI-Groq%20Llama%203.3-orange)
![Methodology](https://img.shields.io/badge/Methodology-CRISP--DM-green)

Este projeto apresenta uma solução de Inteligência Artificial Aplicada para otimizar a gestão de estoques em minimercados autônomos (Smart Convenience Stores). Utilizando uma arquitetura híbrida, o sistema combina processamento de Big Data com modelos de linguagem de larga escala (LLMs) para transformar dados brutos em decisões de reposição justificadas.

## 📋 Problema de Negócio
No modelo de varejo autônomo, cada unidade possui um perfil de consumo único (ex: condomínios residenciais vs. prédios comerciais). A gestão ineficiente leva a:
- **Ruptura de estoque:** Perda de vendas imediata.
- **Excesso de estoque:** Capital imobilizado e desperdício.
- **Perda por vencimento:** Prejuízo direto em itens perecíveis.

## 🚀 A Solução
Um **Agente Inteligente de Apoio à Decisão** que não apenas sugere "o quanto comprar", mas analisa o contexto (feriados, promoções, perfil da loja) e fornece uma justificativa em linguagem natural para o franqueado.

## 🏗️ Arquitetura Híbrida
1. **Engine de Dados (Python/Pandas):** Processa o dataset histórico (125M+ de registros), calcula médias móveis, cobertura de estoque e simula o inventário.
2. **Motor de Regras (Determinístico):** Identifica anomalias operacionais (Estoque Crítico, Risco de Ruptura).
3. **Agente de IA (Probabilístico):** Utiliza o modelo **Llama-3.3-70b via Groq Cloud** para raciocinar sobre as anomalias e gerar recomendações explicáveis.

## 🛠️ Tecnologias Utilizadas
- **Linguagem:** Python 3.14+
- **Processamento de Dados:** Pandas (com processamento em chunks para Big Data).
- **IA Generativa:** Groq Cloud API (Llama 3.3 70B).
- **Validação de Dados:** Pydantic (Garantia de saída estruturada JSON).
- **Ambiente:** Visual Studio Code & Git.
- **Apoio:** Google AI Studio.

## 📊 Metodologia (CRISP-DM)
O projeto seguiu rigorosamente as fases da metodologia CRISP-DM:
1. **Business Understanding:** Definição de KPIs (Redução de ruptura e aumento de giro).
2. **Data Understanding:** EDA realizada sobre o dataset *Favorita Grocery Sales* (Kaggle).
3. **Data Preparation:** Limpeza de vendas negativas, normalização de tipos e simulação sintética de estoque.
4. **Modeling:** Engenharia de Prompt e integração com LLM.
5. **Evaluation:** Validação das recomendações via schemas estruturados.

## 📦 Como Executar
1. Clone o repositório.
2. Instale as dependências: `pip install -r requirements.txt`.
3. Configure sua `GROQ_API_KEY` no arquivo `.env`.
4. Execute o processamento principal: `python main.py`.

## 📈 Resultados do MVP
- Processamento de **20 milhões de registros** de vendas.
- Identificação automática de **47 anomalias críticas** na unidade protótipo (Loja 3 - Quito).
- Geração de recomendações com **98% de confiança** e justificativas contextualizadas.