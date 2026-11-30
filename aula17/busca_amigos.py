import sqlite3
from datetime import date


def calcular_idade(data_nascimento_str):
    if not data_nascimento_str or data_nascimento_str.strip() == '':
        return None
    try:
        nascimento = date.fromisoformat(data_nascimento_str)
        hoje = date.today()
        idade = hoje.year - nascimento.year
        if (hoje.month, hoje.day) < (nascimento.month, nascimento.day):
            idade -= 1
        return idade
    except ValueError:
        return None


def buscar_amigos_por_nome(nome_busca):
    with sqlite3.connect('amigos.db') as conexao:
        conexao.row_factory = sqlite3.Row
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT * FROM amigos WHERE nome LIKE ?",
            (f'%{nome_busca}%',)
        )
        return cursor.fetchall()


def exibir_resultados(resultados):
    if len(resultados) == 0:
        print("⚠️ Nenhum amigo encontrado com esse nome.")
        return
    print(f"\n✅ Encontrado(s) {len(resultados)} amigo(s):")
    print("-" * 50)
    for i, amigo in enumerate(resultados, start=1):
        idade = calcular_idade(amigo['data_nascimento'])
        print(f"{i}. Nome: {amigo['nome']}")
        if idade is not None:
            print(f"   Nascimento: {amigo['data_nascimento']} — Idade: {idade} anos")
        else:
            print(f"   Nascimento: {amigo['data_nascimento']} — Data inválida")
        print("-" * 50)


if __name__ == "__main__":
    print("🔍 Busca de Amigos — Desafio 41")
    print("Digite um nome ou aperte ENTER para sair\n")
    while True:
        nome = input("Nome: ").strip()
        if nome == "":
            print("\n✅ Encerrado!")
            break
        resultados = buscar_amigos_por_nome(nome)
        exibir_resultados(resultados)
        print()
