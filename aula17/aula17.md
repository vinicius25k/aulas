# Aula 17 — Acessando o SQLite com Python, Consultas e SQL Injection

# Resumo da aula

Nesta aula, aprendemos a usar o Python para conectar, consultar e trabalhar com um banco de dados SQLite, sem precisar usar o DB Browser. Usamos o módulo nativo do Python chamado **`sqlite3`**.

Como funciona o acesso ao banco

Para trabalhar com um banco SQLite no Python, precisamos de dois elementos principais:

- Conexão: É a ligação entre o Python e o arquivo do banco de dados. Criamos assim:
  ```python
  import sqlite3
  conexao = sqlite3.connect('amigos.db')

cursor = conexao.cursor()
**Cursor:** É como uma "mão" que executa os comandos SQL e busca os resultados

Usamos `cursor.execute()` para rodar um comando SELECT. Depois existem **3 formas** de pegar os resultados
Por padrão, os resultados vêm como **tuplas**, e só conseguimos acessar pela posição, exemplo: `dados[1]`. Para usar o **nome da coluna**, configuramos assim:
conexao.row_factory = sqlite3.Row

boas praticas:
Usar `with` para abrir e fechar a conexão
Ele garante que a conexão será fechada automaticamente, mesmo se der algum erro. Não precisamos escrever `.close()` manualmente!
with sqlite3.connect('amigos.db') as conexao:
    # trabalha com o banco aqui
Quando sai do bloco, a conexão já está fechada automaticamente!

Sempre tratar erros com `try` e `except`

Evita que o programa feche de repente caso o banco não exista ou haja algum problema de conexão.

Nunca junte strings diretamente no comando SQL

Isso cria uma brecha de segurança chamada SQL Injection, onde alguém pode inserir comandos maliciosos através de um campo de entrada.

Nunca junte strings diretamente no comando SQL

Isso cria uma brecha de segurança chamada SQL Injection, onde alguém pode inserir comandos maliciosos através de um campo de entrada.
cursor.execute(f"SELECT * FROM amigos WHERE nome = '{nome}'")  #  PERIGOSO!
cursor.execute("SELECT * FROM amigos WHERE nome = ?", (nome_busca,))
