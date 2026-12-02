import sqlite3

conector = sqlite3.connect('cadastro.db')
cursor = conector.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS pessoas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    idade INTEGER
)
""")

sql = "INSERT INTO pessoas (nome, idade) VALUES (?, ?)"
dados = ("Maria", 28)
cursor.execute(sql, dados)
conector.commit()
print('Um registro inserido com sucesso.')

lista_dados = [
    ("João", 35),
    ("Ana", 22),
    ("Carlos", 41)
]
cursor.executemany(sql, lista_dados)
conector.commit()
print(f'{len(lista_dados)} registros inseridos com sucesso.')

conector.close()
print('Conexão fechada.')
