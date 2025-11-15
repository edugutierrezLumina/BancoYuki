from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from database import get_db
from models import User
from datetime import datetime

users_bp = Blueprint('users', __name__)

@users_bp.route('/musicians', methods=['GET'])
def get_musicians():
    db = next(get_db())
    try:
        musicians = db.query(User).filter(User.role == 'Musician').all()
        
        musicians_list = []
        for musician in musicians:
            musicians_list.append({
                'id': musician.id,
                'username': musician.username,
                'email': musician.email,
                'firstName': musician.first_name,
                'lastName': musician.last_name,
                'bio': musician.bio,
                'isActive': musician.is_active
            })
        
        return jsonify(musicians_list), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()

@users_bp.route('/create-musician', methods=['POST'])
def create_musician():
    """Crear perfil de músico (solo Manager)"""
    db = next(get_db())
    try:
        data = request.json
        user_role = data.get('user_role')
        
        if user_role != 'Manager':
            return jsonify({'error': 'Solo el Manager puede crear músicos'}), 403
        
        existing = db.query(User).filter(
            (User.username == data['username']) | (User.email == data['email'])
        ).first()
        
        if existing:
            return jsonify({'error': 'Usuario o email ya existe'}), 400
        
        new_musician = User(
            username=data['username'],
            email=data['email'],
            password_hash=generate_password_hash(data['password'], method='pbkdf2:sha256'),
            first_name=data['firstName'],
            last_name=data['lastName'],
            role='Musician',
            bio=data.get('bio', ''),
            is_active=True,
            created_at=datetime.utcnow()
        )
        
        db.add(new_musician)
        db.commit()
        db.refresh(new_musician)
        
        return jsonify({
            'message': 'Músico creado exitosamente',
            'musician': {
                'id': new_musician.id,
                'username': new_musician.username,
                'email': new_musician.email,
                'firstName': new_musician.first_name,
                'lastName': new_musician.last_name
            }
        }), 201
        
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()

@users_bp.route('/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Eliminar usuario (solo Manager)"""
    db = next(get_db())
    try:
        data = request.json
        user_role = data.get('user_role')
        
        if user_role != 'Manager':
            return jsonify({'error': 'Solo el Manager puede eliminar usuarios'}), 403
        
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return jsonify({'error': 'Usuario no encontrado'}), 404
        
        if user.role == 'Manager':
            return jsonify({'error': 'No puedes eliminar al Manager'}), 403
        
        db.delete(user)
        db.commit()
        
        return jsonify({'message': 'Usuario eliminado exitosamente'}), 200
        
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500
    finally:
        db.close()