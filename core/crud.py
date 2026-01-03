# core/crud.py
from database.conexao import conectar
import pandas as pd

def listar_operacoes():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, produto, estacao, operacao, tempo, precedente FROM operacoes ORDER BY id")
    rows = cursor.fetchall()
    conn.close()
    # transforma em DataFrame (útil pro Streamlit)
    if not rows:
        return pd.DataFrame(columns=["id", "produto", "estacao", "operacao", "tempo", "precedente"])
    df = pd.DataFrame([dict(r) for r in rows])
    return df

def inserir_operacao(produto, estacao, operacao, tempo, precedente):
    # insere nova operação no db
    conn = conectar()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO operacoes (produto, estacao, operacao, tempo, precedente)
        VALUES (?, ?, ?, ?, ?)
    """, (produto, estacao, operacao, tempo, precedente))
    conn.commit()
    conn.close()

def excluir_operacao(id_op):
    conn = conectar()
    cur = conn.cursor()
    cur.execute("DELETE FROM operacoes WHERE id = ?", (id_op,))
    conn.commit()
    conn.close()

def atualizar_operacao(id_op, produto, estacao, operacao, tempo, precedente):
    conn = conectar()
    cur = conn.cursor()
    cur.execute("""
        UPDATE operacoes SET 
            produto = ?,
            estacao = ?, 
            operacao = ?, 
            tempo = ?, 
            precedente = ?
        WHERE id = ?
    """, (produto, estacao, operacao, tempo, precedente, id_op))
    conn.commit()
    conn.close()
