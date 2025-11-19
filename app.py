from flask import Flask, request, jsonify
from models.triangulo import calcular_triangulo

app = Flask(__name__)

@app.route("/api/triangulo", methods=["POST"])
def calcular_triangulo_endpoint():

    if not request.is_json:
        return jsonify({"error": "El cuerpo de la solicitud debe ser JSON"}), 400
    
    data = request.get_json()

    campos_requeridos = ["base", "altura", "lado1", "lado2"]
    for campo in campos_requeridos:
        if campo not in data:
            return jsonify({"error": f"El campo {campo} es requerido"}), 400
    
    try:
        base = float(data["base"])
        altura = float(data["altura"])
        lado1 = float(data["lado1"])
        lado2 = float(data["lado2"])

        if base <= 0 or altura <= 0 or lado1 <= 0 or lado2 <= 0:
            return jsonify({"error": "Los valores deben ser positivos"}), 400

        area, perimetro = calcular_triangulo(base, altura, lado1, lado2)

        resultado = {
            "base": base,
            "altura": altura,
            "lado1": lado1,
            "lado2": lado2,
            "area": area,
            "perimetro": perimetro
        }

        return jsonify(resultado), 200

    except ValueError:
        return jsonify({"error": "Los valores deben ser numéricos"}), 400
    

@app.route("/api/triangulo", methods=["GET"])
def ejemplo():
    ejemplo_data = {
        "mensaje": "API DE triangulo REST",
        "ejemplo_body": {
        "base": 10,
        "altura": 5,
        "lado1": 7,
        "lado2": 8
        }
    }
    return jsonify(ejemplo_data),200

if __name__ == "__main__":
    app.run(debug=True)