from flask import Blueprint, request, jsonify
from app.models.user_model import User

user_bp = Blueprint('user_bp', __name__)
users = [] # Aquí se guardarán tus usuarios temporalmente

@user_bp.route('/users', methods=['GET'])
def get_users():
    return jsonify([u.to_dict() for u in users]), 200

@user_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    new_user = User(len(users) + 1, data['username'], data['email'], data['password'])
    users.append(new_user)
    return jsonify(new_user.to_dict()), 201

@user_bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = next((u for u in users if u.id == user_id), None)
    if user:
        return jsonify(user.to_dict()), 200
    return jsonify({"error": "User not found"}), 404