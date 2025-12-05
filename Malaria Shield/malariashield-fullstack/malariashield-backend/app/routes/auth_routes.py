from flask import Blueprint, request, jsonify
from ..models import User
from .. import db
from passlib.hash import pbkdf2_sha256 as sha256
from flask_jwt_extended import create_access_token

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    if not username or not email or not password:
        return jsonify({'msg':'Missing fields'}), 400
    if User.query.filter((User.username==username)|(User.email==email)).first():
        return jsonify({'msg':'User exists'}), 400
    user = User(username=username, email=email, password_hash=sha256.hash(password))
    db.session.add(user)
    db.session.commit()
    access_token = create_access_token(identity=user.id)
    return jsonify({'token': access_token, 'user': user.to_dict()})

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    email = data.get('email')
    password = data.get('password')
    if not email or not password:
        return jsonify({'msg':'Missing fields'}), 400
    user = User.query.filter_by(email=email).first()
    if not user or not sha256.verify(password, user.password_hash):
        return jsonify({'msg':'Invalid credentials'}), 401
    access_token = create_access_token(identity=user.id)
    return jsonify({'token': access_token, 'user': user.to_dict()})
