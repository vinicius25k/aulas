# Sistema de Cadastro - PABD

## Sobre o projeto

Este projeto foi desenvolvido para a disciplina de Programação com Acesso a Banco de Dados (PABD).

A aplicação utiliza o banco de dados criado no primeiro bimestre e permite cadastrar, consultar, editar e excluir registros das tabelas cursos, pessoas e gafanhotos.

## Tecnologias utilizadas

- Python 3.12
- Flask
- MySQL
- MySQL Connector
- HTML
- CSS

## Requisitos

- Python instalado.
- MySQL Server 8.0 instalado e em execução.
- MySQL Workbench para configurar o banco de dados.

## Configuração do banco de dados

1. Abra o MySQL Workbench e conecte-se ao servidor local.
2. Abra o arquivo `cadastro.sql` pelo menu File > Open SQL Script.
3. Execute todo o arquivo para criar o banco de dados e as tabelas.
4. Abra e execute o arquivo `dados.sql` uma única vez para inserir os dados de exemplo.

Atenção: utilize um banco novo ou faça um backup antes de executar o arquivo de criação, pois ele pode substituir tabelas existentes.

## Configuração e execução da aplicação

Abra o terminal dentro da pasta `projeto`.

Crie o ambiente virtual:

`python -m venv .venv`

Instale as dependências:

`.\.venv\Scripts\python.exe -m pip install -r requirements.txt`

Execute a aplicação:

`.\.venv\Scripts\python.exe app.py`

Digite a senha do usuário root do MySQL quando for solicitada.

A aplicação utiliza o servidor localhost, porta 3306, e o banco de dados cadastro.

Abra o navegador e acesse:

http://127.0.0.1:5000/

## Funcionalidades

- Cadastro de registros (INSERT).
- Consulta de registros (SELECT).
- Edição de registros (UPDATE).
- Exclusão de registros (DELETE).

Essas operações estão disponíveis para as três tabelas do banco de dados.

## Relacionamento entre tabelas

A tabela gafanhotos possui uma chave estrangeira chamada `curso`, que referencia a chave primária `idcurso` da tabela cursos.

O sistema permite selecionar um curso ao cadastrar ou editar um gafanhoto.

Foi utilizado o LEFT JOIN para consultar os gafanhotos e seus respectivos cursos, permitindo também a exibição dos gafanhotos que ainda não possuem um curso associado.