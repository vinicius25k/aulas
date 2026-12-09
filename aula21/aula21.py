import sqlite3

def excluir_pessoa():
    conexao = sqlite3.connect("cadastro.db")
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM pessoas")

    for pessoa in cursor.fetchall():
        print(pessoa)

    try:
        codigo = int(input("Digite o código da pessoa: "))
    except ValueError:
        print("Código inválido.")
        conexao.close()
        return

    cursor.execute(
        "SELECT * FROM pessoas WHERE id = ?", (codigo,)
    )

    pessoa = cursor.fetchone()

    if pessoa is None:
        print("Pessoa não encontrada.")
    else:
        print(pessoa)
        confirmacao = input("Confirma a exclusão? [S/N]: ")

        if confirmacao.upper() == "S":
            cursor.execute(
                "DELETE FROM pessoas WHERE id = ?", (codigo,)
            )
            conexao.commit()
            print("Pessoa excluída com sucesso.")
        else:
            print("Exclusão cancelada.")

    conexao.close()

excluir_pessoa()
