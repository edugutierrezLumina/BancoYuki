from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    first_name = Column(String(50))
    last_name = Column(String(50))
    
    # Roles: Manager, Content_Admin, Musician, Listener
    role = Column(String(20), default='Listener')
    
    profile_image = Column(String(255))
    bio = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    albums = relationship("Album", back_populates="artist", foreign_keys="Album.artist_id")
    songs = relationship("Song", back_populates="artist", foreign_keys="Song.artist_id")
    playlists = relationship("Playlist", back_populates="owner")
    activity_logs = relationship("ActivityLog", back_populates="user")
    
    # FIXED: Especificar qué foreign key usar para la relación requests
    requests = relationship(
        "MusicianRequest", 
        back_populates="musician",
        foreign_keys="MusicianRequest.musician_id"
    )

class Album(Base):
    __tablename__ = 'albums'
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    artist_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    cover_image = Column(String(255))
    release_date = Column(DateTime)
    genre = Column(String(50))
    description = Column(Text)
    is_visible = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    artist = relationship("User", back_populates="albums", foreign_keys=[artist_id])
    songs = relationship("Song", back_populates="album")

class Song(Base):
    __tablename__ = 'songs'
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False, index=True)
    artist_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    album_id = Column(Integer, ForeignKey('albums.id'), nullable=True)
    
    file_path = Column(String(500), nullable=False)
    duration = Column(Integer)  # Duración en segundos
    
    lyrics = Column(Text)
    genre = Column(String(50))
    
    play_count = Column(Integer, default=0)
    is_visible = Column(Boolean, default=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relaciones
    artist = relationship("User", back_populates="songs", foreign_keys=[artist_id])
    album = relationship("Album", back_populates="songs")
    activity_logs = relationship("ActivityLog", back_populates="song")

class Playlist(Base):
    __tablename__ = 'playlists'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    owner_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    description = Column(Text)
    is_public = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    owner = relationship("User", back_populates="playlists")
    songs = relationship("PlaylistSong", back_populates="playlist")

class PlaylistSong(Base):
    __tablename__ = 'playlist_songs'
    
    id = Column(Integer, primary_key=True, index=True)
    playlist_id = Column(Integer, ForeignKey('playlists.id'), nullable=False)
    song_id = Column(Integer, ForeignKey('songs.id'), nullable=False)
    position = Column(Integer, default=0)
    added_at = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    playlist = relationship("Playlist", back_populates="songs")

class MusicianRequest(Base):
    __tablename__ = 'musician_requests'
    
    id = Column(Integer, primary_key=True, index=True)
    musician_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    request_type = Column(String(50), nullable=False)  # 'visibility', 'lyrics', 'metadata'
    song_id = Column(Integer, ForeignKey('songs.id'), nullable=True)
    album_id = Column(Integer, ForeignKey('albums.id'), nullable=True)
    
    description = Column(Text)
    data = Column(Text)  # JSON con los cambios solicitados
    
    status = Column(String(20), default='Pending')  # Pending, Approved, Rejected
    reviewed_by = Column(Integer, ForeignKey('users.id'), nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    reviewed_at = Column(DateTime, nullable=True)
    
    # Relaciones - FIXED: Especificar foreign_keys explícitamente
    musician = relationship(
        "User", 
        back_populates="requests", 
        foreign_keys=[musician_id]
    )

class ActivityLog(Base):
    __tablename__ = 'activity_logs'
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    action = Column(String(50), nullable=False)  # play, upload, delete, etc.
    song_id = Column(Integer, ForeignKey('songs.id'), nullable=True)
    details = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    user = relationship("User", back_populates="activity_logs")
    song = relationship("Song", back_populates="activity_logs")