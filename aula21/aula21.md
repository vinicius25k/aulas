# Aula 21 - Excluindo registros com segurança

Nessa aula foi apresentada a operação Delete do CRUD, que permite excluir registros de um banco de dados.

Para realizar uma exclusão segura, é necessário listar os registros, solicitar o código da pessoa, verificar se ela existe e pedir uma confirmação antes de excluir.

Foram utilizados os comandos SELECT, DELETE e WHERE, além do método fetchone() para consultar um registro específico.

## Perguntas e respostas

**Como remover um registro em um banco de dados?**

Utilizando o comando DELETE do SQL com a condição WHERE para identificar o registro.

**Qual é o passo a passo para a exclusão segura?**

1. Listar os registros cadastrados.
2. Solicitar o código do registro.
3. Verificar se o registro existe.
4. Mostrar os dados e pedir confirmação.
5. Realizar a exclusão.

**Como montar o comando DELETE?**

Utilizando DELETE FROM nome_da_tabela WHERE id = ?, passando o código do registro como parâmetro para garantir mais segurança.
