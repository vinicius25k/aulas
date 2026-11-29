Aula 16 – Introdução aos bancos de dados com SQLite
Resumo da aula
Nesta aula, aprendemos o que é um banco de dados e como ele pode ser usado para guardar informações de um programa. Quando os dados ficam apenas na memória RAM, eles podem ser perdidos quando o programa é fechado. Por isso, é importante salvar as informações em algum lugar para poder utilizá-las depois.
Banco de dados e tabelas
Um banco de dados serve para armazenar informações de forma organizada. Nos bancos relacionais, os dados ficam separados em tabelas, que são formadas por colunas e linhas:
- Campos: são as colunas da tabela e indicam quais informações serão guardadas.
- Registros: são as linhas, onde ficam os dados cadastrados.
- Chave primária (PRIMARY KEY): serve para identificar cada registro, sem repetir sua identificação.
Comandos SQL
Também vimos que SQL é a linguagem usada para trabalhar com bancos de dados. Alguns comandos apresentados são:
- CREATE TABLE: cria uma tabela.
- INSERT INTO: adiciona informações.
- SELECT: mostra ou consulta os dados de uma tabela.
É possível usar consultas para procurar informações específicas, em vez de mostrar todos os registros.
SQLite e a atividade prática
O SQLite foi o banco de dados usado na aula. Ele é leve e salva os dados em um arquivo, sem precisar configurar um servidor para essa atividade. Também foi apresentado o DB Browser for SQLite, que permite criar o banco, montar tabelas, inserir informações e visualizar os registros.

Na demonstração, foi criado um banco para guardar informações de amigos, como nome e data de nascimento. Depois, foram adicionados alguns registros e feitas consultas para visualizar os dados.
Como usar os arquivos desta pasta
Nesta pasta há dois arquivos SQL:
- estrutura.sql: cria a tabela amigos no banco de dados. Esse arquivo deve ser executado primeiro.
- dados_exemplo.sql: adiciona alguns registros fictícios à tabela. Ele é opcional e só precisa ser executado se quiser testar o banco com exemplos.
Para utilizar os arquivos:
1. Abra o DB Browser for SQLite e crie um banco chamado amigos.db dentro desta pasta.
2. Entre na opção Executar SQL.
3. Abra o arquivo estrutura.sql e execute o comando que está nele.
4. Se quiser adicionar os exemplos, execute também o arquivo dados_exemplo.sql.
5. Na opção Navegar Dados, escolha a tabela amigos para ver as informações cadastradas.
Se não quiser usar os dados de exemplo, basta executar somente o arquivo estrutura.sql.
Sobre o arquivo .gitignore
O banco criado (amigos.db) fica salvo no computador e não deve ser enviado para o GitHub. Para evitar isso, o arquivo .gitignore, que fica na pasta principal do repositório, deve conter estas linhas:
*.db
*.sqlite
*.sqlite3
Os arquivos .sql e o resumo .md devem ser enviados normalmente para o repositório. Eles permitem que outra pessoa crie a tabela e, se quiser, adicione os dados de exemplo.
