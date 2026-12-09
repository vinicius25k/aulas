import sqlite3

def atualizar_pessoa():
    conexao = sqlite3.connect("cadastro.db")
    cursor = conexao.cursor()

    try:
        codigo = int(input("Digite o código da pessoa: "))

        cursor.execute(
            "SELECT nome, altura FROM pessoas WHERE id = ?",
            (codigo,)
        )

        pessoa = cursor.fetchone()

        if pessoa is None:
            print("Pessoa não encontrada.")
            return

        print("Nome atual:", pessoa[0])
        print("Altura atual:", pessoa[1])

        nome = input("Novo nome: ").strip()
        altura = input("Nova altura: ").strip()

        if not nome:
            nome = pessoa[0]

        if not altura:
            altura = pessoa[1]
        else:
            altura = float(altura.replace(",", "."))

            if altura <= 0:
                print("Altura inválida.")
                return

        cursor.execute(
            "UPDATE pessoas SET nome = ?, altura = ? WHERE id = ?",
            (nome, altura, codigo)
        )

        conexao.commit()
        print("Cadastro atualizado com sucesso.")

    except ValueError:
        print("Valor inválido.")

    finally:
        conexao.close()

atualizar_pessoa()
