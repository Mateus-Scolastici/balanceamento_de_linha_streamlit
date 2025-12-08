def balancear_linha(tasks, ciclos, tempo_por_ciclo):
    # Exemplo de lógica de balanceamento simples
    total_tempo = sum(tempo_por_ciclo.get(t, 0) * ciclos.get(t, 0) for t in tasks)
    tempo_medio = total_tempo / len(tasks) if tasks else 0
    estacoes = []
    acumulado = 0
    estacao = []
    for t in tasks:
        acumulado += tempo_por_ciclo.get(t, 0) * ciclos.get(t, 0)
        estacao.append(t)
        if acumulado >= tempo_medio:
            estacoes.append(estacao)
            estacao = []
            acumulado = 0
    if estacao:
        estacoes.append(estacao)
    return estacoes

def outra_funcao_exemplo(valor):
    return valor * 2
