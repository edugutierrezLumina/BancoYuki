from flask import Blueprint, request, jsonify
from database import get_db
from models import Song, User, Album, ActivityLog
from sqlalchemy import desc
from datetime import datetime

songs_bp = Blueprint('songs', __name__)

@songs_bp.route('/', methods=['GET'])
def get_songs():
    db = next(get_db())
    try:
        role = request.args.get('role', 'Listener')

        query = db.query(Song)

        if role not in ['Manager', 'Moderator', 'Musician']:
            query = query.filter(Song.is_visible == True)

        songs = query.order_by(desc(Song.created_at)).all()

        songs_list = []
        for song in songs:
            artist = db.query(User).filter(User.id == song.artist_id).first()
            album = db.query(Album).filter(Album.id == song.album_id).first() if song.album_id else None

            songs_list.append({
                'id': song.id,
                'title': song.title,
                'artist': {
                    'id': artist.id,
                    'name': f"{artist.first_name} {artist.last_name}",
                    'username': artist.username
                } if artist else None,
                'album': {
                    'id': album.id,
                    'title': album.title
                } if album else None,
                'file_path': song.file_path,
                'duration': song.duration,
                'genre': song.genre,
                'playCount': song.play_count,
                'isVisible': song.is_visible
            })

        return jsonify(songs_list), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()

@songs_bp.route('/<int:song_id>', methods=['GET'])
def get_song(song_id):
    db = next(get_db())
    try:
        song = db.query(Song).filter(Song.id == song_id).first()
        if not song:
            return jsonify({'error': 'Canción no encontrada'}), 404

        artist = db.query(User).filter(User.id == song.artist_id).first()
        album = db.query(Album).filter(Album.id == song.album_id).first() if song.album_id else None

        song_data = {
            'id': song.id,
            'title': song.title,
            'artist': {
                'id': artist.id,
                'name': f"{artist.first_name} {artist.last_name}",
                'username': artist.username
            } if artist else None,
            'album': {
                'id': album.id,
                'title': album.title
            } if album else None,
            'file_path': song.file_path,
            'duration': song.duration,
            'lyrics': song.lyrics or '',
            'genre': song.genre,
            'playCount': song.play_count,
            'isVisible': song.is_visible
        }

        return jsonify(song_data), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()

@songs_bp.route('/<int:song_id>/play', methods=['POST'])
def increment_play_count(song_id):
    db = next(get_db())
    try:
        song = db.query(Song).filter(Song.id == song_id).first()
        if not song:
            return jsonify({'error': 'Canción no encontrada'}), 404

        song.play_count = (song.play_count or 0) + 1
        db.commit()

        # Registrar en logs
        data = request.json
        user_id = data.get('user_id')
        if user_id:
            log = ActivityLog(
                user_id=user_id,
                action='play',
                song_id=song.id,
                details=f"Reproducción de la canción '{song.title}'",
                timestamp=datetime.utcnow()
            )
            db.add(log)
            db.commit()

        return jsonify({'message': 'Reproducción registrada', 'playCount': song.play_count}), 200

    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()

@songs_bp.route('/<int:song_id>', methods=['PUT'])
def update_song(song_id):
    """Editar canción (Manager o Músico dueño)"""
    db = next(get_db())
    try:
        data = request.json
        user_id = data.get('user_id')
        user_role = data.get('user_role')
        
        song = db.query(Song).filter(Song.id == song_id).first()
        if not song:
            return jsonify({'error': 'Canción no encontrada'}), 404
        
        # Verificar permisos
        if user_role != 'Manager' and song.artist_id != int(user_id):
            return jsonify({'error': 'No tienes permisos para editar esta canción'}), 403
        
        # Actualizar campos
        if 'title' in data:
            song.title = data['title']
        if 'genre' in data:
            song.genre = data['genre']
        if 'lyrics' in data:
            song.lyrics = data['lyrics']
        if 'album_id' in data:
            song.album_id = data['album_id'] if data['album_id'] else None
        if 'duration' in data:
            song.duration = data['duration']
        
        song.updated_at = datetime.utcnow()
        db.commit()
        
        return jsonify({'message': 'Canción actualizada exitosamente'}), 200
        
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()

@songs_bp.route('/<int:song_id>/visibility', methods=['PATCH'])
def toggle_visibility(song_id):
    """Mostrar/Ocultar canción (solo Manager)"""
    db = next(get_db())
    try:
        data = request.json
        user_role = data.get('user_role')
        
        if user_role != 'Manager':
            return jsonify({'error': 'Solo el Manager puede cambiar la visibilidad'}), 403
        
        song = db.query(Song).filter(Song.id == song_id).first()
        if not song:
            return jsonify({'error': 'Canción no encontrada'}), 404
        
        song.is_visible = not song.is_visible
        db.commit()
        
        return jsonify({
            'message': 'Visibilidad actualizada',
            'isVisible': song.is_visible
        }), 200
        
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()

@songs_bp.route('/<int:song_id>', methods=['DELETE'])
def delete_song(song_id):
    """Eliminar canción (solo Manager)"""
    db = next(get_db())
    try:
        data = request.json
        user_role = data.get('user_role')
        
        if user_role != 'Manager':
            return jsonify({'error': 'Solo el Manager puede eliminar canciones'}), 403
        
        song = db.query(Song).filter(Song.id == song_id).first()
        if not song:
            return jsonify({'error': 'Canción no encontrada'}), 404
        
        db.delete(song)
        db.commit()
        
        return jsonify({'message': 'Canción eliminada exitosamente'}), 200
        
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()