Aula 19 — Cadastro em Massa e Individual com Python e SQLite

Perguntas do início da aula

Pergunta 1

Qual a diferença entre execute() e executemany() no SQLite com Python?

Resposta:
O método execute() executa apenas um comando de cada vez. Você usa ele quando quer inserir, alterar ou buscar um registro só. Já o executemany() executa o mesmo comando várias vezes, usando uma lista com vários conjuntos de dados. Ele é feito para quando você precisa cadastrar muitas informações de uma só vez, sem precisar repetir o mesmo código.

Pergunta 2

Precisamos executar commit() a cada inserção ou podemos fazer apenas uma vez no final?

Resposta:
Quando você usa execute() para um cadastro individual, é bom usar o commit() logo depois, para garantir que aquele dado seja salvo. Quando você usa executemany() para cadastrar vários de uma vez, basta usar o commit() uma única vez, depois que todos os dados forem enviados. Se você não usar o commit(), as mudanças não ficam salvas no banco de dados.

Resumo do que foi feito

- Passo 1: Importamos a biblioteca sqlite3 e conectamos ao banco de dados
- Passo 2: Criamos a tabela para guardar os dados
- Passo 3: Mostramos como cadastrar um registro por vez
- Passo 4: Mostramos como cadastrar vários registros de uma só vez
- Passo 5: Fechamos a conexão com o banco
