import sqlite3

def listar_pessoas():
    with sqlite3.connect("cadastro.db") as conexao:
        cursor = conexao.cursor()
        cursor.execute("SELECT * FROM pessoas ORDER BY nome")
        registros = cursor.fetchall()

        if registros:
            for pessoa in registros:
                print(pessoa)
        else:
            print("Nenhuma pessoa cadastrada.")

def buscar_pessoas():
    nome = input("Digite o nome: ").strip()

    if not nome:
        print("Digite um nome válido.")
        return

    with sqlite3.connect("cadastro.db") as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT * FROM pessoas WHERE nome LIKE ? ORDER BY nome",
            (f"%{nome}%",)
        )

        registros = cursor.fetchall()

        if registros:
            for pessoa in registros:
                print(pessoa)
        else:
            print("Nenhuma pessoa encontrada.")

listar_pessoas()
buscar_pessoas()
