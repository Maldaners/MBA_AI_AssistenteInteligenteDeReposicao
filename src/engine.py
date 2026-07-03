import pandas as pd
import numpy as np

def simulate_stock(df_vendas, initial_stock=50.0): # Forçado para Float
    df = df_vendas.sort_values(['item_nbr', 'date']).copy()
    # Inicializa como float para aceitar decimais das vendas
    df['estoque_atual'] = float(initial_stock)
    
    for item in df['item_nbr'].unique():
        mask = df['item_nbr'] == item
        vendas = df.loc[mask, 'unit_sales'].values
        datas = df.loc[mask, 'date'].values
        
        estoque = np.zeros(len(vendas), dtype=np.float64)
        estoque[0] = max(0, initial_stock - vendas[0])
        
        for i in range(1, len(vendas)):
            # Converte data para saber o dia da semana
            dt = pd.to_datetime(datas[i])
            reposicao = 40.0 if dt.dayofweek == 0 else 0.0
            estoque[i] = max(0, estoque[i-1] - vendas[i] + reposicao)
        
        df.loc[mask, 'estoque_atual'] = estoque
    
    return df

def calculate_metrics(df):
    # Garante que unit_sales seja float para o cálculo da média
    df['unit_sales'] = df['unit_sales'].astype(float)
    df['media_vendas_7d'] = df.groupby('item_nbr')['unit_sales'].transform(
        lambda x: x.rolling(7, min_periods=1).mean()
    )
    df['cobertura_dias'] = df['estoque_atual'] / df['media_vendas_7d'].replace(0, 0.001)
    return df

def detect_anomalies(row):
    gatilhos = []
    if row['estoque_atual'] <= 5: gatilhos.append("estoque_critico")
    if row['unit_sales'] > (row['media_vendas_7d'] * 2) and row['media_vendas_7d'] > 0: 
        gatilhos.append("pico_venda_anomalo")
    if row['cobertura_dias'] < 2: gatilhos.append("risco_ruptura_imediato")
    if pd.notna(row.get('onpromotion')) and row['onpromotion'] == True: 
        gatilhos.append("produto_em_promocao")
    return gatilhos