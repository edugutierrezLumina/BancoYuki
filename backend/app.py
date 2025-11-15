from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from routes.songs import songs_bp
from routes.metrics import metrics_bp
from routes.users import users_bp
from routes.upload import upload_bp
from flask import send_from_directory
import os

# Cargar variables de entorno
load_dotenv()

# Importar configuración de BD
from database import create_tables

# Importar SOLO auth por ahora
from routes.auth import auth_bp

# Crear aplicación Flask
app = Flask(__name__)
CORS(app)

# Configuración
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'clave_secreta_por_defecto')
app.config['UPLOAD_FOLDER'] = os.getenv('UPLOAD_FOLDER', 'backend/uploads')
app.config['MAX_CONTENT_LENGTH'] = int(os.getenv('MAX_FILE_SIZE', 52428800))  # 50MB

# Crear carpetas de uploads
os.makedirs('uploads/songs', exist_ok=True)
os.makedirs('uploads/covers', exist_ok=True)
os.makedirs('uploads/profiles', exist_ok=True)

# Registrar SOLO auth blueprint por ahora
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(songs_bp, url_prefix='/api/songs')
app.register_blueprint(metrics_bp, url_prefix='/api/metrics')
app.register_blueprint(users_bp, url_prefix='/api/users')
app.register_blueprint(upload_bp, url_prefix='/api/upload')


# Ruta principal
@app.route('/')
def index():
    return jsonify({
        'message': '🎵 API de Biblioteca Musical - PROJECT YUKI',
        'version': '1.0',
        'status': 'online',
        'endpoints': {
            'auth': '/api/auth',
            'login': '/api/auth/login',
            'register': '/api/auth/register'
        }
    })

# Ruta de salud
@app.route('/health')
def health():
    return jsonify({'status': 'OK', 'message': 'Servidor funcionando'}), 200

# Manejo de errores
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Ruta no encontrada'}), 404

@app.route('/uploads/songs/<filename>')
def serve_song(filename):
    return send_from_directory('uploads/songs', filename)

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Error interno del servidor'}), 500

@app.errorhandler(413)
def request_entity_too_large(error):
    return jsonify({'error': 'Archivo demasiado grande. Máximo 50MB'}), 413

# Ejecutar servidor
if __name__ == '__main__':
    print("🎵 Iniciando PROJECT YUKI - Biblioteca Musical...")
    print("📁 Creando tablas de la base de datos...")
    create_tables()
    print("✅ Tablas creadas!")
    print("🚀 Servidor iniciado en http://localhost:5000")
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )