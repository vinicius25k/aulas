# Aula 20 - Read: Listar e buscar dados

Nessa aula foi apresentada a operação Read do CRUD, que serve para consultar os dados cadastrados no banco de dados.

Foram utilizados os comandos SELECT, ORDER BY, WHERE e LIKE para listar, ordenar e buscar pessoas pelo nome ou por parte dele.

Também foi abordado o uso de parâmetros nas consultas para evitar SQL Injection.

## Perguntas e respostas

**Como usar o SELECT SQL em Python?**

Utilizando o método execute() do cursor para executar a consulta e fetchall() para obter os resultados.

**Como garantir mais segurança ao usar SELECT?**

Utilizando consultas com parâmetros, evitando inserir diretamente os dados digitados pelo usuário no comando SQL.

**Como listar todos os registros de uma tabela?**

Utilizando SELECT * FROM nome_da_tabela. Também podemos utilizar ORDER BY para ordenar os registros.

**Como realizar uma busca de dados em uma tabela?**

Utilizando WHERE para definir uma condição e LIKE para buscar um nome ou parte dele.
