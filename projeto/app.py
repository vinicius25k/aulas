from flask import Flask, render_template, request, redirect
from conexao import conectar
from getpass import getpass

app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/cursos")
def cursos():
    conexao = conectar(senha)
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("""
        SELECT cursos.*, COUNT(gafanhotos.id) AS total_alunos
        FROM cursos
        LEFT JOIN gafanhotos
        ON cursos.idcurso = gafanhotos.curso
        GROUP BY cursos.idcurso
    """)
    registros = cursor.fetchall()

    cursor.close()
    conexao.close()

    return render_template("cursos.html", cursos=registros)


@app.route("/cursos/cadastrar", methods=["POST"])
def cadastrar_curso():
    nome = request.form["nome"]
    descricao = request.form["descricao"]
    carga = request.form["carga"]
    totaulas = request.form["totaulas"]
    ano = request.form["ano"]

    conexao = conectar(senha)
    cursor = conexao.cursor()

    sql = """INSERT INTO cursos
             (nome, descricao, carga, totaulas, ano)
             VALUES (%s, %s, %s, %s, %s)"""

    cursor.execute(sql, (nome, descricao, carga, totaulas, ano))
    conexao.commit()

    cursor.close()
    conexao.close()

    return redirect("/cursos")

@app.route("/cursos/editar/<int:id>", methods=["GET", "POST"])
def editar_curso(id):
    conexao = conectar(senha)
    cursor = conexao.cursor(dictionary=True)

    if request.method == "POST":
        nome = request.form["nome"]
        descricao = request.form["descricao"]
        carga = request.form["carga"]
        totaulas = request.form["totaulas"]
        ano = request.form["ano"]

        sql = """UPDATE cursos
                 SET nome=%s, descricao=%s, carga=%s,
                 totaulas=%s, ano=%s
                 WHERE idcurso=%s"""

        cursor.execute(sql, (nome, descricao, carga, totaulas, ano, id))
        conexao.commit()

        cursor.close()
        conexao.close()

        return redirect("/cursos")

    cursor.execute("SELECT * FROM cursos WHERE idcurso=%s", (id,))
    curso = cursor.fetchone()

    cursor.close()
    conexao.close()

    if curso is None:
        return "Curso não encontrado", 404

    return render_template("editar_curso.html", curso=curso)

@app.route("/cursos/excluir/<int:id>", methods=["POST"])
def excluir_curso(id):
    conexao = conectar(senha)
    cursor = conexao.cursor()

    cursor.execute("DELETE FROM cursos WHERE idcurso=%s", (id,))
    conexao.commit()

    cursor.close()
    conexao.close()

    return redirect("/cursos")

@app.route("/pessoas")
def pessoas():
    conexao = conectar(senha)
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("SELECT * FROM pessoas")
    registros = cursor.fetchall()

    cursor.close()
    conexao.close()

    return render_template("pessoas.html", pessoas=registros)


@app.route("/pessoas/cadastrar", methods=["POST"])
def cadastrar_pessoa():
    nome = request.form["nome"]
    idade = request.form["idade"]
    cidade = request.form["cidade"]

    conexao = conectar(senha)
    cursor = conexao.cursor()

    sql = "INSERT INTO pessoas (nome, idade, cidade) VALUES (%s, %s, %s)"
    cursor.execute(sql, (nome, idade, cidade))
    conexao.commit()

    cursor.close()
    conexao.close()

    return redirect("/pessoas")


@app.route("/pessoas/editar/<int:id>", methods=["GET", "POST"])
def editar_pessoa(id):
    conexao = conectar(senha)
    cursor = conexao.cursor(dictionary=True)

    if request.method == "POST":
        nome = request.form["nome"]
        idade = request.form["idade"]
        cidade = request.form["cidade"]

        sql = "UPDATE pessoas SET nome=%s, idade=%s, cidade=%s WHERE id=%s"
        cursor.execute(sql, (nome, idade, cidade, id))
        conexao.commit()

        cursor.close()
        conexao.close()

        return redirect("/pessoas")

    cursor.execute("SELECT * FROM pessoas WHERE id=%s", (id,))
    pessoa = cursor.fetchone()

    cursor.close()
    conexao.close()

    if pessoa is None:
        return "Pessoa não encontrada", 404

    return render_template("editar_pessoa.html", pessoa=pessoa)


@app.route("/pessoas/excluir/<int:id>", methods=["POST"])
def excluir_pessoa(id):
    conexao = conectar(senha)
    cursor = conexao.cursor()

    cursor.execute("DELETE FROM pessoas WHERE id=%s", (id,))
    conexao.commit()

    cursor.close()
    conexao.close()

    return redirect("/pessoas")

@app.route("/gafanhotos")
def gafanhotos():
    conexao = conectar(senha)
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("""
    SELECT gafanhotos.*, cursos.nome AS nome_curso
    FROM gafanhotos
    LEFT JOIN cursos
    ON gafanhotos.curso = cursos.idcurso
""")
    registros = cursor.fetchall()
    cursor.execute("SELECT idcurso, nome FROM cursos")
    cursos = cursor.fetchall()

    cursor.close()
    conexao.close()

    return render_template("gafanhotos.html", gafanhotos=registros, cursos = cursos)


@app.route("/gafanhotos/cadastrar", methods=["POST"])
def cadastrar_gafanhoto():
    nome = request.form["nome"]
    profissao = request.form["profissao"]
    nascimento = request.form["nascimento"]
    sexo = request.form["sexo"]
    peso = request.form["peso"]
    altura = request.form["altura"]
    nacionalidade = request.form["nacionalidade"]
    curso = request.form["curso"] or None

    conexao = conectar(senha)
    cursor = conexao.cursor()

    sql = """INSERT INTO gafanhotos
             (nome, profissao, nascimento, sexo, peso, altura, nacionalidade, curso)
             VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""

    cursor.execute(sql, (nome, profissao, nascimento, sexo, peso, altura, nacionalidade, curso))
    conexao.commit()

    cursor.close()
    conexao.close()

    return redirect("/gafanhotos")


@app.route("/gafanhotos/editar/<int:id>", methods=["GET", "POST"])
def editar_gafanhoto(id):
    conexao = conectar(senha)
    cursor = conexao.cursor(dictionary=True)

    if request.method == "POST":
        nome = request.form["nome"]
        profissao = request.form["profissao"]
        nascimento = request.form["nascimento"]
        sexo = request.form["sexo"]
        peso = request.form["peso"]
        altura = request.form["altura"]
        nacionalidade = request.form["nacionalidade"]
        curso = request.form["curso"] or None

        sql = """UPDATE gafanhotos
         SET nome=%s, profissao=%s, nascimento=%s,
         sexo=%s, peso=%s, altura=%s, nacionalidade=%s, curso=%s
         WHERE id=%s"""

        cursor.execute(sql, (nome, profissao, nascimento, sexo, peso, altura, nacionalidade, curso, id))
        conexao.commit()

        cursor.close()
        conexao.close()

        return redirect("/gafanhotos")

    cursor.execute("SELECT * FROM gafanhotos WHERE id=%s", (id,))
    gafanhoto = cursor.fetchone()
    cursor.execute("SELECT idcurso, nome FROM cursos")
    cursos = cursor.fetchall()

    cursor.close()
    conexao.close()

    if gafanhoto is None:
        return "Gafanhoto não encontrado", 404

    return render_template("editar_gafanhoto.html", gafanhoto=gafanhoto, cursos=cursos)


@app.route("/gafanhotos/excluir/<int:id>", methods=["POST"])
def excluir_gafanhoto(id):
    conexao = conectar(senha)
    cursor = conexao.cursor()

    cursor.execute("DELETE FROM gafanhotos WHERE id=%s", (id,))
    conexao.commit()

    cursor.close()
    conexao.close()

    return redirect("/gafanhotos")

if __name__ == "__main__":
    senha = getpass("Senha do MySQL: ")
    app.run(debug=False)