import sqlite3

def conectar():
    conn = sqlite3.connect("database/linha.db")
    conn.row_factory = sqlite3.Row  # <<< ESSENCIAL !!!
    return conn
