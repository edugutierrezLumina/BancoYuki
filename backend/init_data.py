from werkzeug.security import generate_password_hash
from database import SessionLocal, create_tables
from models import User, Album, Song
from datetime import datetime


def init_database():
    print("🎵 Creando tablas de la base de datos...")
    create_tables()
    print("✅ Tablas creadas exitosamente!")
    
    db = SessionLocal()
    
    try:
        # Verificar si ya hay usuarios
        existing_users = db.query(User).count()
        if existing_users > 0:
            print("⚠️ La base de datos ya tiene usuarios. Saltando inicialización.")
            db.rollback()
            db.close()
            return
        
        print("🎭 Creando usuarios predeterminados...")
        
        # 1. MANAGER (Gerente)
        manager = User(
            username="manager",
            email="manager@musiclibrary.com",
            password_hash=generate_password_hash("manager123", method='pbkdf2:sha256'),
            first_name="Admin",
            last_name="Manager",
            role="Manager",
            bio="Gerente principal de la biblioteca musical",
            is_active=True,
            created_at=datetime.utcnow()
        )
        db.add(manager)
        
        # 2. MODERATOR (Moderador de Contenido)
        moderator = User(
            username='moderator',
            email='moderator@musiclibrary.com',
            password_hash=generate_password_hash('mod123', method='pbkdf2:sha256'),
            first_name='Carlos',
            last_name='Moderador',
            role='Moderator',
            bio='Moderador de contenido musical',
            is_active=True,
            created_at=datetime.utcnow()
        )
        db.add(moderator)
        
        # 3. MÚSICOS (Musicians)
        
        # Morat
        morat = User(
            username="morat",
            email="morat@musiclibrary.com",
            password_hash=generate_password_hash("morat123", method='pbkdf2:sha256'),
            first_name="Morat",
            last_name="Banda",
            role="Musician",
            bio="Banda colombiana de pop rock",
            is_active=True,
            created_at=datetime.utcnow()
        )
        db.add(morat)
        
        # Grupo Niche
        niche = User(
            username="gruponiche",
            email="niche@musiclibrary.com",
            password_hash=generate_password_hash("niche123", method='pbkdf2:sha256'),
            first_name="Grupo",
            last_name="Niche",
            role="Musician",
            bio="Legendaria orquesta de salsa colombiana",
            is_active=True,
            created_at=datetime.utcnow()
        )
        db.add(niche)
        
        # Joji
        joji = User(
            username="joji",
            email="joji@musiclibrary.com",
            password_hash=generate_password_hash("joji123", method='pbkdf2:sha256'),
            first_name="Joji",
            last_name="Miller",
            role="Musician",
            bio="Artista japonés-australiano de R&B y lo-fi",
            is_active=True,
            created_at=datetime.utcnow()
        )
        db.add(joji)
        
        # Sabrina Carpenter
        sabrina = User(
            username="sabrinacarpenter",
            email="sabrina@musiclibrary.com",
            password_hash=generate_password_hash("sabrina123", method='pbkdf2:sha256'),
            first_name="Sabrina",
            last_name="Carpenter",
            role="Musician",
            bio="Cantante y actriz estadounidense de pop",
            is_active=True,
            created_at=datetime.utcnow()
        )
        db.add(sabrina)
        
        # 4. LISTENERS (Escuchas)
        listener1 = User(
            username="listener1",
            email="listener1@musiclibrary.com",
            password_hash=generate_password_hash("listener123", method='pbkdf2:sha256'),
            first_name="Juan",
            last_name="Escucha",
            role="Listener",
            bio="Amante de la música",
            is_active=True,
            created_at=datetime.utcnow()
        )
        db.add(listener1)
        
        db.commit()
        print("✅ Usuarios creados exitosamente!")
        
        # Crear álbumes de ejemplo
        print("💿 Creando álbumes de ejemplo...")
        
        album_morat = Album(
            title="Balas Perdidas",
            artist_id=morat.id,
            genre="Pop Rock",
            description="Álbum debut de Morat",
            release_date=datetime(2015, 10, 30),
            is_visible=True,
            created_at=datetime.utcnow()
        )
        db.add(album_morat)
        
        album_niche = Album(
            title="Grupo Niche - Grandes Éxitos",
            artist_id=niche.id,
            genre="Salsa",
            description="Los mejores éxitos de la orquesta",
            release_date=datetime(1990, 1, 1),
            is_visible=True,
            created_at=datetime.utcnow()
        )
        db.add(album_niche)
        
        album_joji = Album(
            title="Nectar",
            artist_id=joji.id,
            genre="R&B",
            description="Segundo álbum de estudio",
            release_date=datetime(2020, 9, 25),
            is_visible=True,
            created_at=datetime.utcnow()
        )
        db.add(album_joji)
        
        album_sabrina = Album(
            title="Emails I Can't Send",
            artist_id=sabrina.id,
            genre="Pop",
            description="Quinto álbum de estudio",
            release_date=datetime(2022, 7, 15),
            is_visible=True,
            created_at=datetime.utcnow()
        )
        db.add(album_sabrina)
        
        db.commit()
        print("✅ Álbumes creados exitosamente!")
        
        # Crear canciones de ejemplo con URLs de prueba
        print("🎵 Creando canciones de ejemplo...")
        
        songs = [
            Song(
                title="Mi Nuevo Vicio",
                artist_id=morat.id,
                album_id=album_morat.id,
                file_path="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3",
                duration=215,
                genre="Pop Rock",
                lyrics="No sé quién la eligió, no sé quién nos presentó...",
                play_count=0,
                is_visible=True,
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow()
            ),
            Song(
                title="Cómo Te Atreves",
                artist_id=morat.id,
                album_id=album_morat.id,
                file_path="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3",
                duration=203,
                genre="Pop Rock",
                lyrics="Cómo te atreves a volver...",
                play_count=0,
                is_visible=True,
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow()
            ),
            Song(
                title="Cali Pachanguero",
                artist_id=niche.id,
                album_id=album_niche.id,
                file_path="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3",
                duration=280,
                genre="Salsa",
                lyrics="Cali, Cali, pachanguero...",
                play_count=0,
                is_visible=True,
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow()
            ),
            Song(
                title="Sanctuary",
                artist_id=joji.id,
                album_id=album_joji.id,
                file_path="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3",
                duration=180,
                genre="R&B",
                lyrics="In the clear, yet everything I see is blurry...",
                play_count=0,
                is_visible=True,
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow()
            ),
            Song(
                title="Nonsense",
                artist_id=sabrina.id,
                album_id=album_sabrina.id,
                file_path="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-5.mp3",
                duration=165,
                genre="Pop",
                lyrics="I think I got an ex but I forgot him...",
                play_count=0,
                is_visible=True,
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow()
            )
        ]
        
        for song in songs:
            db.add(song)
        
        db.commit()
        print("✅ Canciones creadas exitosamente!")
        
        print("\n🎉 ¡Base de datos inicializada completamente!")
        print("\n📋 CREDENCIALES DE ACCESO:")
        print("=" * 50)
        print("MANAGER (Control Total):")
        print("  Usuario: manager | Contraseña: manager123")
        print("\nMODERATOR (Moderación de Contenido):")
        print("  Usuario: moderator | Contraseña: mod123")
        print("\nMÚSICOS:")
        print("  Usuario: morat | Contraseña: morat123")
        print("  Usuario: gruponiche | Contraseña: niche123")
        print("  Usuario: joji | Contraseña: joji123")
        print("  Usuario: sabrinacarpenter | Contraseña: sabrina123")
        print("\nLISTENER:")
        print("  Usuario: listener1 | Contraseña: listener123")
        print("=" * 50)
        
    except Exception as e:
        db.rollback()
        print(f"❌ ERROR: {str(e)}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_database()