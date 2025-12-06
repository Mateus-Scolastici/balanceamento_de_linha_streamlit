# core/calculos.py
import pandas as pd

def calcular_takt(tempo_disponivel, demanda):
    if demanda <= 0:
        return float('inf')
    return tempo_disponivel / demanda

def carga_por_estacao(df):
    # df espera colunas: estacao, tempo
    if df.empty:
        return pd.Series(dtype=float)
    return df.groupby("estacao")["tempo"].sum().sort_index()

def detectar_gargalos(carga_estacao, takt):
    if takt == float('inf'):
        return pd.Series(dtype=float)
    return carga_estacao[carga_estacao > takt]
