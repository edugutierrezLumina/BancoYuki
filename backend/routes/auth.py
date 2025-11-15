from flask import Blueprint, request, jsonify
from werkzeug.security import check_password_hash, generate_password_hash
from database import get_db
from models import User, ActivityLog
from datetime import datetime

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    db = next(get_db())
    
    try:
        print(f"🔍 Intentando login con usuario: {data.get('username')}")
        
        # Buscar usuario
        user = db.query(User).filter(User.username == data['username']).first()
        
        if not user:
            print(f"❌ Usuario '{data.get('username')}' NO ENCONTRADO")
            db.rollback()
            return jsonify({'error': 'Usuario no encontrado'}), 401
        
        print(f"✅ Usuario encontrado: {user.username}")
        print(f"🔐 Hash almacenado: {user.password_hash[:50]}...")
        
        # Verificar contraseña
        password_valid = check_password_hash(user.password_hash, data['password'])
        print(f"🔑 Contraseña válida: {password_valid}")
        
        if not password_valid:
            print(f"❌ Contraseña INCORRECTA para {user.username}")
            db.rollback()
            return jsonify({'error': 'Contraseña incorrecta'}), 401
        
        if not user.is_active:
            db.rollback()
            return jsonify({'error': 'Cuenta desactivada'}), 403
        
        # Registrar login
        log = ActivityLog(
            user_id=user.id,
            action='login',
            details=f'Login exitoso de {user.username}',
            timestamp=datetime.utcnow()
        )
        db.add(log)
        db.commit()
        
        print(f"✅ LOGIN EXITOSO para {user.username}")
        
        return jsonify({
            'message': 'Login exitoso',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'firstName': user.first_name,
                'lastName': user.last_name,
                'role': user.role,
                'profileImage': user.profile_image,
                'bio': user.bio
            }
        }), 200
        
    except Exception as e:
        db.rollback()
        print(f"💥 ERROR EN LOGIN: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Error en el servidor: {str(e)}'}), 500
    finally:
        db.close()

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.json
    db = next(get_db())
    
    try:
        # Verificar si el usuario ya existe
        existing_user = db.query(User).filter(
            (User.username == data['username']) | (User.email == data['email'])
        ).first()
        
        if existing_user:
            db.rollback()
            return jsonify({'error': 'Usuario o email ya existe'}), 400
        
        # Crear hash de contraseña con el MISMO método que init_data.py
        password_hash = generate_password_hash(data['password'], method='pbkdf2:sha256')
        
        # Crear nuevo usuario
        new_user = User(
            username=data['username'],
            email=data['email'],
            password_hash=password_hash,
            first_name=data.get('firstName', ''),
            last_name=data.get('lastName', ''),
            role='Listener',
            is_active=True,
            created_at=datetime.utcnow()
        )
        
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        print(f"✅ Usuario registrado: {new_user.username}")
        
        return jsonify({
            'message': 'Usuario registrado exitosamente',
            'user': {
                'id': new_user.id,
                'username': new_user.username,
                'email': new_user.email,
                'role': new_user.role
            }
        }), 201
        
    except Exception as e:
        db.rollback()
        print(f"💥 ERROR EN REGISTRO: {str(e)}")
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()

@auth_bp.route('/logout', methods=['POST'])
def logout():
    return jsonify({'message': 'Logout exitoso'}), 200