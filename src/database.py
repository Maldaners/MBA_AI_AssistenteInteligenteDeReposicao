import pandas as pd
import os

def resolve_csv_path(base_path, filename):
    path = os.path.join(base_path, filename)
    if os.path.isdir(path):
        potential_file = os.path.join(path, filename)
        if os.path.exists(potential_file):
            return potential_file
    return path

def load_processed_data(base_path="data"):
    try:
        skus_path = os.path.join(base_path, "processed", "skus_selecionados.csv")
        df_skus = pd.read_csv(skus_path)
        raw_path = os.path.join(base_path, "raw")
        df_stores = pd.read_csv(resolve_csv_path(raw_path, "stores.csv"))
        df_items = pd.read_csv(resolve_csv_path(raw_path, "items.csv"))
        df_holidays = pd.read_csv(resolve_csv_path(raw_path, "holidays_events.csv"), parse_dates=['date'])
        return df_skus, df_stores, df_items, df_holidays
    except Exception as e:
        print(f"❌ Erro ao carregar dados: {e}")
        return None

def get_store_vendas(store_id, skus, base_path="data/raw"):
    train_path = resolve_csv_path(base_path, "train.csv")
    print(f"🔍 Validando: {train_path}")
    
    df_header = pd.read_csv(train_path, nrows=0)
    colunas_reais = df_header.columns.tolist()
    
    colunas_necessarias = ['date', 'store_nbr', 'item_nbr', 'unit_sales']
    if 'onpromotion' in colunas_reais:
        colunas_necessarias.append('onpromotion')
    
    usecols = [c for c in colunas_necessarias if c in colunas_reais]
    
    print(f"⚙️ Iniciando leitura (pulando linhas malformadas se houver)...")
    chunks = pd.read_csv(train_path, 
                         chunksize=1000000, 
                         parse_dates=['date'],
                         usecols=usecols,
                         on_bad_lines='skip', # Pula linhas com erro de coluna
                         engine='c',
                         low_memory=True)
    
    filtered_chunks = []
    try:
        for i, chunk in enumerate(chunks):
            mask = (chunk['store_nbr'] == store_id) & (chunk['item_nbr'].isin(skus))
            subset = chunk[mask].copy()
            if not subset.empty:
                filtered_chunks.append(subset)
            if i % 10 == 0 and i > 0:
                print(f"   ... processados {i} milhões ...")
    except Exception as e:
        print(f"⚠️ Aviso: Interrupção na leitura dos chunks: {e}")
    
    if not filtered_chunks: return pd.DataFrame()
    return pd.concat(filtered_chunks).assign(unit_sales=lambda x: x['unit_sales'].clip(lower=0))