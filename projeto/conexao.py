import mysql.connector
from getpass import getpass


def conectar(senha):
    return mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=senha,
        database="cadastro"
    )


if __name__ == "__main__":
    senha = getpass("Senha do MySQL: ")
    conexao = conectar(senha)
    print("Conexão realizada com sucesso!")
    conexao.close()