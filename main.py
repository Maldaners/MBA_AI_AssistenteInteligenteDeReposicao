import os
import pandas as pd
from dotenv import load_dotenv

# Importações dos nossos módulos internos
from src.database import load_processed_data, get_store_vendas
from src.engine import simulate_stock, calculate_metrics, detect_anomalies
from src.agent import ReposicaoAgent

# Carregar chaves de API do arquivo .env
load_dotenv()

def main():
    print("==================================================")
    print("   ASSISTENTE INTELIGENTE DE REPOSIÇÃO (MBA)     ")
    print("==================================================")

    # --- FASE 1 & 2: DATA UNDERSTANDING ---
    print("\n[1/4] Carregando metadados e definições da EDA...")
    data = load_processed_data()
    if data is None:
        return
    df_skus, df_stores, df_items, df_holidays = data
    lista_skus = df_skus['item_nbr'].tolist()

    # --- FASE 3: DATA PREPARATION ---
    print(f"\n[2/4] Filtrando vendas da Loja 3 (Processando chunks)...")
    # Loja 3 selecionada na EDA como protótipo
    df_vendas = get_store_vendas(store_id=3, skus=lista_skus)
    
    if df_vendas.empty:
        print("❌ Erro: Nenhum dado de venda encontrado.")
        return

    # Cruzar com metadados dos produtos (família e perecibilidade)
    df_vendas = df_vendas.merge(df_items[['item_nbr', 'family', 'perishable']], on='item_nbr')

    print("Calculando estoque simulado e indicadores de giro...")
    df_final = simulate_stock(df_vendas)
    df_final = calculate_metrics(df_final)

    # --- FASE 4: MODELING (Engine de Regras + LLM) ---
    print("\n[3/4] Identificando anomalias operacionais...")
    
    # Vamos analisar o cenário do último dia disponível no dataset
    ultima_data = df_final['date'].max()
    cenario_hoje = df_final[df_final['date'] == ultima_data].copy()
    cenario_hoje['gatilhos'] = cenario_hoje.apply(detect_anomalies, axis=1)

    # Selecionar apenas produtos que possuem pelo menos um gatilho de alerta
    alertas = cenario_hoje[cenario_hoje['gatilhos'].map(len) > 0]
    
    print(f"✅ Processamento concluído para: {ultima_data.date()}")
    print(f"📊 Total de produtos com anomalias: {len(alertas)}")

    # --- FASE 5: EVALUATION (Intervenção da IA) ---
    if not alertas.empty:
        print("\n[4/4] Iniciando análise do Agente de IA (Groq/Llama)...")
        
        contexto_loja = {
            "perfil": "Condomínio Residencial Familiar de Grande Porte",
            "cidade": "Quito"
        }
        
        agent = ReposicaoAgent()
        
        # Para o protótipo do MBA, vamos analisar os 3 primeiros casos críticos
        # para demonstrar a capacidade de raciocínio da IA sem gastar muitos tokens.
        amostra_ia = alertas.head(3)
        
        for _, row in amostra_ia.iterrows():
            print(f"\n--- 🤖 Analisando SKU: {row['item_nbr']} ({row['family']}) ---")
            print(f"Status: Estoque={row['estoque_atual']:.1f} | Gatilhos={row['gatilhos']}")
            
            recomendacao = agent.analisar_produto(row, contexto_loja)
            
            if recomendacao:
                print(f"📢 DECISÃO DA IA: {recomendacao.acao_recommended}")
                print(f"📦 QUANTIDADE: {recomendacao.quantidade_recomendada} unidades")
                print(f"⚠️ RISCO: {recomendacao.risco_identificado}")
                print(f"💡 JUSTIFICATIVA: {recomendacao.justificativa}")
                print(f"⭐ CONFIANÇA: {recomendacao.nivel_confianca}")
    else:
        print("\n✅ Todas as métricas de estoque estão dentro da normalidade.")

    print("\n==================================================")
    print("        PROCESSO FINALIZADO COM SUCESSO          ")
    print("==================================================")

if __name__ == "__main__":
    main()