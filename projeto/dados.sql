USE cadastro;

INSERT INTO cursos
(nome, descricao, carga, totaulas, ano)
VALUES
('HTML5', 'Curso de HTML5', 40, 37, 2014),
('Algoritmos', 'Logica de programacao', 20, 15, 2014),
('Python', 'Curso de Python', 60, 45, 2026);

INSERT INTO pessoas
(nome, idade, cidade)
VALUES
('Ana', 20, 'Natal'),
('Bruno', 25, 'Recife'),
('Carla', 22, 'Fortaleza');

INSERT INTO gafanhotos
(nome, profissao, nascimento, sexo, peso, altura, nacionalidade)
VALUES
('Lucas', 'Programador', '2000-05-10', 'M', 70.00, 1.75, 'Brasil'),
('Julia', 'Professora', '1998-08-20', 'F', 60.00, 1.65, 'Brasil');