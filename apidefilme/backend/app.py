from flask import Flask, jsonify, request

app = Flask(__name__)

filmes = [
    {
        "id": 1,
        "titulo": "Clube da Luta",
        "genero": "Drama",
        "ano": 1999
    },
    {
        "id": 2,
        "titulo": "Matrix",
        "genero": "Ficção Científica",
        "ano": 1999
    }
]

@app.route("/")
def home():
    return jsonify({
        "mensagem": "API de Filmes funcionando 🎬"
    })

@app.route("/filmes", methods=["GET"])
def get_filmes():
    return jsonify(filmes)

@app.route("/filmes/<int:id>", methods=["GET"])
def get_filme(id):
    for filme in filmes:
        if filme["id"] == id:
            return jsonify(filme)
    return jsonify({"erro": "Filme não encontrado"}), 404

# POST - adicionar novo filme
@app.route("/filmes", methods=["POST"])
def add_filme():
    novo_filme = request.json

    filme = {
        "id": len(filmes) + 1,
        "titulo": novo_filme["Titulo"],
        "genero": novo_filme["Genero"],
        "ano": novo_filme["ano"]
    }

    filmes.append(filme)
    return jsonify(filme), 201

if __name__ == "__main__":
    app.run(debug=True)
