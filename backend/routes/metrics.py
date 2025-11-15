from flask import Blueprint, request, jsonify
from database import get_db
from models import Song, User, Album, ActivityLog
from sqlalchemy import func, desc
from datetime import datetime, timedelta

metrics_bp = Blueprint('metrics', __name__)

@metrics_bp.route('/overview', methods=['GET'])
def get_overview():
    db = next(get_db())
    
    try:
        role = request.args.get('role', 'Listener')
        
        if role not in ['Manager', 'Content_Admin']:
            return jsonify({'error': 'Acceso denegado'}), 403
        
        # Contar totales
        total_users = db.query(User).count()
        total_musicians = db.query(User).filter(User.role == 'Musician').count()
        total_listeners = db.query(User).filter(User.role == 'Listener').count()
        total_songs = db.query(Song).count()
        total_albums = db.query(Album).count()
        
        # Total de reproducciones
        total_plays = db.query(func.sum(Song.play_count)).scalar() or 0
        
        # Canciones más reproducidas
        top_songs = db.query(Song).order_by(desc(Song.play_count)).limit(10).all()
        
        top_songs_list = []
        for song in top_songs:
            artist = db.query(User).filter(User.id == song.artist_id).first()
            top_songs_list.append({
                'id': song.id,
                'title': song.title,
                'artist': f"{artist.first_name} {artist.last_name}" if artist else 'Desconocido',
                'playCount': song.play_count
            })
        
        # Actividad reciente
        recent_activity = db.query(ActivityLog).order_by(desc(ActivityLog.timestamp)).limit(20).all()
        
        activity_list = []
        for log in recent_activity:
            user = db.query(User).filter(User.id == log.user_id).first()
            song = db.query(Song).filter(Song.id == log.song_id).first() if log.song_id else None
            
            activity_list.append({
                'id': log.id,
                'action': log.action,
                'user': user.username if user else 'Desconocido',
                'song': song.title if song else None,
                'details': log.details,
                'timestamp': log.timestamp.isoformat() if log.timestamp else None
            })
        
        metrics = {
            'totalUsers': total_users,
            'totalMusicians': total_musicians,
            'totalListeners': total_listeners,
            'totalSongs': total_songs,
            'totalAlbums': total_albums,
            'totalPlays': total_plays,
            'topSongs': top_songs_list,
            'recentActivity': activity_list
        }
        
        return jsonify(metrics), 200
        
    except Exception as e:
        print(f"Error en metrics: {str(e)}")
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()