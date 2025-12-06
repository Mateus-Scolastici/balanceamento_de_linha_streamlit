# core/simulacao.py
# Módulo simples para simulações "what-if"
from core.calculos import calcular_takt, carga_por_estacao, detectar_gargalos
import pandas as pd

def simular_novo_takt(df, novo_tempo_disponivel, demanda):
    takt = calcular_takt(novo_tempo_disponivel, demanda)
    carga = carga_por_estacao(df)
    gargalos = detectar_gargalos(carga, takt)
    return {
        "takt": takt,
        "carga": carga,
        "gargalos": gargalos
    }
