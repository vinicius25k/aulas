# Aula 22 - Alteração de registros

Nessa aula foi apresentada a operação Update do CRUD, utilizada para atualizar informações cadastradas no banco de dados.

Foi mostrado como buscar uma pessoa pelo código, alterar seu nome e altura, validar os novos dados e manter os valores anteriores quando os campos não forem preenchidos.

Com essa operação, foram concluídas as quatro operações do CRUD: Create, Read, Update e Delete.

## Perguntas e respostas

**Como alterar um registro em um banco de dados?**

Utilizando o comando UPDATE do SQL para modificar os dados de um registro existente.

**Quais são os passos para uma alteração efetiva?**

1. Solicitar o código do registro.
2. Verificar se o registro existe.
3. Mostrar os dados atuais.
4. Receber e validar os novos dados.
5. Executar e confirmar a atualização.

**Como montar o comando UPDATE?**

Utilizando UPDATE nome_da_tabela SET campo = ? WHERE id = ?, passando os novos valores e o código do registro como parâmetros.
