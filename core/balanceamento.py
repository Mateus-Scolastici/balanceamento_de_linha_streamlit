# core/balanceamento.py
# Implementação simples de RPW (Ranked Positional Weight)
import pandas as pd
from collections import defaultdict

def calcular_peso_posicional(df):
    """
    df: DataFrame com colunas ['operacao', 'tempo', 'precedente']
    Retorna DataFrame com coluna 'peso' = tempo + soma tempos dos sucessores (aprox.)
    NOTA: implementamos de forma simplificada: para cada operação,
    somamos tempos de operações que a têm como precedente direta (não recursivo).
    """
    df2 = df.copy()
    df2['peso'] = df2['tempo']
    # mapa operacao -> tempo
    tempo_map = df2.set_index('operacao')['tempo'].to_dict()
    # soma tempos de sucessores diretos
    for op in df2['operacao'].tolist():
        succ_time = df2[df2['precedente'] == op]['tempo'].sum()
        df2.loc[df2['operacao'] == op, 'peso'] += succ_time
    return df2.sort_values('peso', ascending=False).reset_index(drop=True)

def rpw_balancear(df_operacoes, takt):
    """
    df_operacoes: DataFrame com colunas ['id','produto','estacao','operacao','tempo','precedente']
    takt: tempo por ciclo (segundos)
    Retorna: dict {estacao_index: [operacoes]} e série carga_por_estacao
    """
    if df_operacoes.empty:
        return {}, {}

    # Para balanceamento simples, ignoramos estações atuais e remapearmos
    ops = df_operacoes[['operacao', 'tempo', 'precedente']].drop_duplicates().reset_index(drop=True)
    ops_pesos = calcular_peso_posicional(ops)

    estacoes = []
    carga = []
    estacoes_ops = defaultdict(list)
    current_time = 0
    est_index = 1

    for _, row in ops_pesos.iterrows():
        tempo = float(row['tempo'])
        if current_time + tempo <= takt or current_time == 0:
            # adiciona na estação atual
            estacoes_ops[f"E{est_index}"].append(row['operacao'])
            current_time += tempo
        else:
            # nova estação
            est_index += 1
            current_time = tempo
            estacoes_ops[f"E{est_index}"].append(row['operacao'])

    # calcular carga por estação (soma tempos)
    carga_est = {}
    for est, ops_list in estacoes_ops.items():
        t = ops[ops['operacao'].isin(ops_list)]['tempo'].sum()
        carga_est[est] = t

    carga_series = pd.Series(carga_est).sort_index()

    return dict(estacoes_ops), carga_series
