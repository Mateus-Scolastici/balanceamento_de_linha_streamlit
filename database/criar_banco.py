import sqlite3
import os

# garante que a pasta existe
if not os.path.exists("database"):
    os.makedirs("database")

conn = sqlite3.connect("database/linha.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS operacoes")

cursor.execute("""
CREATE TABLE operacoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    produto TEXT NOT NULL,
    estacao TEXT NOT NULL,
    operacao TEXT NOT NULL,
    tempo REAL NOT NULL,
    precedente TEXT
)
""")

dados_iniciais = [
    ("Produto A", "E1", "Corte", 12.5, None),
    ("Produto A", "E2", "Furação", 9.0, "Corte"),
    ("Produto A", "E3", "Acabamento", 7.2, "Furação"),

    ("Produto B", "E1", "Montagem Base", 15.0, None),
    ("Produto B", "E2", "Montagem Final", 11.3, "Montagem Base"),
]

cursor.executemany("""
INSERT INTO operacoes (produto, estacao, operacao, tempo, precedente)
VALUES (?, ?, ?, ?, ?)
""", dados_iniciais)

conn.commit()
conn.close()

print("Banco criado com sucesso!")
