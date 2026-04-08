from flask import Flask, jsonify

# Inicializamos la aplicación Flask
app = Flask(__name__)

# Simulamos una base de datos con un catálogo básico de autos
catalogo_autos = [
    {
        "id": 1,
        "marca": "Toyota",
        "modelo": "Corolla",
        "año": 2022,
        "precio": 450000.00,
        "color": "Blanco",
    },
    {
        "id": 2,
        "marca": "Honda",
        "modelo": "Civic",
        "año": 2023,
        "precio": 520000.00,
        "color": "Negro",
    },
    {
        "id": 3,
        "marca": "Nissan",
        "modelo": "Sentra",
        "año": 2021,
        "precio": 380000.00,
        "color": "Rojo",
    },
    {
        "id": 4,
        "marca": "Volkswagen",
        "modelo": "Jetta",
        "año": 2024,
        "precio": 495000.00,
        "color": "Plata",
    },
]

# Definimos la ruta (endpoint) del microservicio para obtener los autos
@app.route("/api/autos", methods=["GET"])
def obtener_autos():
    # Convertimos la lista a formato JSON estándar
    return jsonify(
        {
            "status": "success",
            "total_resultados": len(catalogo_autos),
            "data": catalogo_autos,
        }
    )

# Punto de entrada de la aplicación
if __name__ == "__main__":
    # Replit requiere host 0.0.0.0 y puerto 8080 para exponer el servicio
    app.run(host='0.0.0.0', port=8080)