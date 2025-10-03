import sqlite3

import sqlite3

banco= sqlite3.connect('restaurante.db')

cursor= banco.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    telefone TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS pratos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    preço TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS pedido (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_cliente TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS item_pedido(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_pedido TEXT NOT NULL,
    id_prato TEXT,
    quantidade TEXT
)
""")

cursor.execute("INSERT INTO clientes (id, nome, telefone) VALUES (6, 'Julia', '11 97562-8580')")
cursor.execute("INSERT INTO clientes (id, nome, telefone) VALUES (1, 'Beatriz', '11 97282-8550')")
cursor.execute("INSERT INTO clientes (id, nome, telefone) VALUES (3, 'Ricardo', '11 97853-6780')")
cursor.execute("INSERT INTO clientes (id, nome, telefone) VALUES (4, 'Ana Helena', '11 97222-8573')")




banco.commit()
banco.close()











































