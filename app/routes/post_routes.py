from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.post_service import PostService
from app.utils.decorators import role_required

post_bp = Blueprint('posts', __name__)

@post_bp.route('', methods=['GET'])
@jwt_required()
def get_posts():
    posts = PostService.get_all_posts()
    return jsonify([{"id": p.id, "title": p.title, "content": p.content, "author_id": p.user_id} for p in posts]), 200

@post_bp.route('/<int:post_id>', methods=['GET'])
@jwt_required()
def get_post(post_id):
    post = PostService.get_post_by_id(post_id)
    if not post:
        return jsonify({"error": "Post not found"}), 404
    return jsonify({"id": post.id, "title": post.title, "content": post.content, "author_id": post.user_id}), 200

@post_bp.route('', methods=['POST'])
@jwt_required()
@role_required(['admin', 'editor'])
def create_post():
    data = request.get_json()
    title = data.get('title')
    content = data.get('content')
    user_id = get_jwt_identity()
    
    if not title or not content:
        return jsonify({"error": "Missing fields"}), 400
        
    post = PostService.create_post(title, content, user_id)
    return jsonify({"id": post.id, "message": "Post created"}), 201

@post_bp.route('/<int:post_id>', methods=['PUT'])
@jwt_required()
@role_required(['admin', 'editor'])
def update_post(post_id):
    data = request.get_json()
    post = PostService.update_post(post_id, **data)
    if not post:
        return jsonify({"error": "Post not found"}), 404
    return jsonify({"message": "Post updated"}), 200

@post_bp.route('/<int:post_id>', methods=['DELETE'])
@jwt_required()
@role_required(['admin'])
def delete_post(post_id):
    success = PostService.delete_post(post_id)
    if not success:
        return jsonify({"error": "Post not found"}), 404
    return jsonify({"message": "Post deleted"}), 200

# Helper route for Frontend Form Handling
@post_bp.route('/create', methods=['POST'])
def frontend_create_post():
    from flask import session, redirect, url_for, flash
    if 'token' not in session or session.get('role') not in ['admin', 'editor']:
        return redirect(url_for('frontend.login'))
        
    title = request.form.get('title')
    content = request.form.get('content')
    user_id = session.get('user_id')
    
    PostService.create_post(title, content, user_id)
    flash("Post created successfully!", "success")
    return redirect(url_for('frontend.dashboard'))

@post_bp.route('/delete/<int:post_id>', methods=['POST'])
def frontend_delete_post(post_id):
    from flask import session, redirect, url_for, flash
    if session.get('role') != 'admin':
        flash("Forbidden", "danger")
        return redirect(url_for('frontend.dashboard'))
        
    PostService.delete_post(post_id)
    flash("Post deleted!", "success")
    return redirect(url_for('frontend.dashboard'))
