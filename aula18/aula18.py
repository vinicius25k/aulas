import sqlite3

conexao = sqlite3.connect("cadastro.db")
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS pessoas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL
    )
""")

# Create - cadastrar
cursor.execute("INSERT INTO pessoas (nome) VALUES (?)", ("Pedro",))

# Read - consultar
cursor.execute("SELECT * FROM pessoas")
print(cursor.fetchall())

# Update - atualizar
cursor.execute("UPDATE pessoas SET nome = ? WHERE id = ?", ("Lucas", 1))

# Delete - excluir
cursor.execute("DELETE FROM pessoas WHERE id = ?", (1,))

conexao.commit()
conexao.close()
