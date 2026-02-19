from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app.services.user_service import UserService
from app.utils.decorators import role_required

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/users', methods=['GET'])
@jwt_required()
@role_required(['admin'])
def get_users():
    users = UserService.get_all_users()
    return jsonify([{"id": u.id, "username": u.username, "email": u.email, "role": u.role} for u in users]), 200

@admin_bp.route('/users/<int:user_id>/role', methods=['PUT'])
@jwt_required()
@role_required(['admin'])
def update_role(user_id):
    data = request.get_json()
    new_role = data.get('role')
    if not new_role:
        return jsonify({"error": "Role is required"}), 400
        
    user = UserService.update_user_role(user_id, new_role)
    if not user:
        return jsonify({"error": "User not found"}), 404
        
    return jsonify({"message": f"User role updated to {new_role}"}), 200

@admin_bp.route('/users/<int:user_id>', methods=['DELETE'])
@jwt_required()
@role_required(['admin'])
def delete_user(user_id):
    success = UserService.delete_user(user_id)
    if not success:
        return jsonify({"error": "User not found"}), 404
    return jsonify({"message": "User deleted"}), 200
