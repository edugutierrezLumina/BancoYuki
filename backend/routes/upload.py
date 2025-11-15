from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
from database import get_db
from models import Song, User, Album
from datetime import datetime
import os

upload_bp = Blueprint('upload', __name__)

ALLOWED_EXTENSIONS = {'mp3', 'mp4', 'wav'}
UPLOAD_FOLDER = 'uploads/songs'

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@upload_bp.route('/song', methods=['POST'])
def upload_song():
    db = next(get_db())
    
    try:
        # Verificar que hay un archivo
        if 'file' not in request.files:
            return jsonify({'error': 'No se encontró archivo'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'Archivo vacío'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Formato no permitido. Solo MP3, MP4, WAV'}), 400
        
        # Obtener datos del formulario
        title = request.form.get('title')
        artist_id = request.form.get('artist_id')
        genre = request.form.get('genre', 'Unknown')
        duration = request.form.get('duration', 0)
        lyrics = request.form.get('lyrics', '')
        album_id = request.form.get('album_id', None)
        
        if not title or not artist_id:
            return jsonify({'error': 'Título y artista son requeridos'}), 400
        
        # Verificar que el artista existe
        artist = db.query(User).filter(User.id == artist_id).first()
        if not artist:
            return jsonify({'error': 'Artista no encontrado'}), 404
        
        # Crear nombre seguro para el archivo
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        new_filename = f"{artist_id}_{timestamp}_{filename}"
        
        # Crear carpeta si no existe
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        
        # Guardar archivo
        file_path = os.path.join(UPLOAD_FOLDER, new_filename)
        file.save(file_path)
        
        # Crear registro en base de datos
        new_song = Song(
            title=title,
            artist_id=artist_id,
            album_id=album_id if album_id else None,
            file_path=file_path,
            duration=int(duration) if duration else 0,
            lyrics=lyrics,
            genre=genre,
            play_count=0,
            is_visible=True,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        
        db.add(new_song)
        db.commit()
        db.refresh(new_song)
        
        print(f"✅ Canción subida: {new_song.title} por artista ID {artist_id}")
        
        return jsonify({
            'message': 'Canción subida exitosamente',
            'song': {
                'id': new_song.id,
                'title': new_song.title,
                'file_path': new_song.file_path,
                'artist_id': new_song.artist_id
            }
        }), 201
        
    except Exception as e:
        db.rollback()
        print(f"💥 ERROR EN UPLOAD: {str(e)}")
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()