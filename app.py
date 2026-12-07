from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def inicio():
    return jsonify({
        "mensaje": "Mi API Flask funciona correctamente"
    })

@app.route("/pedidos")
def pedidos():
    return jsonify({
        "pedidos": [
            {"id": 1, "producto": "Laptop"},
            {"id": 2, "producto": "Mouse"}
        ]
    })

if __name__ == "__main__":
    app.run(debug=True) 