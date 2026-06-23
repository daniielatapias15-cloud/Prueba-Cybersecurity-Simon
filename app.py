from flask import Flask, request, jsonify
import jwt

app = Flask(__name__)

# V-10: HARDCODED CREDENTIALS (Falla intencional para que la detecte el detector de secretos)
# Dejar llaves secretas en el código es un riesgo crítico de seguridad.
SECRET_KEY = "AWS_SECRET_ACCESS_KEY_FAKE_TEST_ONLY_DO_NOT_USE"

@app.route('/')
def inicio():
    return jsonify({"mensaje": "API de Telemetría FleetSec activa"}), 200

# V-02: BROKEN AUTHENTICATION / JWT ALG:NONE (Falla intencional para el VAPT)
# Esta ruta recibe un token JWT pero simula aceptar el algoritmo 'none' inseguro.
@app.route('/api/v1/admin', methods=['POST'])
def zona_admin():
    auth_header = request.headers.get('Authorization')
    if not auth_header:
        return jsonify({"error": "Token ausente"}), 401
    
    try:
        # Falla: Se decodifica sin verificar la firma de forma estricta para simular la vulnerabilidad
        token = auth_header.split(" ")[1]
        datos = jwt.decode(token, options={"verify_signature": False})
        return jsonify({"status": "Acceso concedido", "usuario": datos.get("user")}), 200
    except Exception as e:
        return jsonify({"error": "Token inválido"}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
    