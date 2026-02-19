from flask import Blueprint, render_template, session, redirect, url_for, flash, request
from app.services.auth_service import AuthService
from app.services.post_service import PostService
from app.services.user_service import UserService

frontend_bp = Blueprint('frontend', __name__)

@frontend_bp.route('/')
def index():
    if 'token' in session:
        return redirect(url_for('frontend.dashboard'))
    return render_template('auth/login.html')

@frontend_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role', 'viewer')
        
        response, status = AuthService.register(username, email, password, role)
        if status == 201:
            flash("Registration successful! Please login.", "success")
            return redirect(url_for('frontend.login'))
        flash(response.get('error', 'Registration failed'), "danger")
        
    return render_template('auth/register.html')

@frontend_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        response, status = AuthService.login(username, password)
        if status == 200:
            session['token'] = response['access_token']
            # Decoding role for session simplified for demo
            from app.models.user import User
            user = User.query.filter_by(username=username).first()
            session['user_id'] = user.id
            session['username'] = user.username
            session['role'] = user.role
            return redirect(url_for('frontend.dashboard'))
        flash("Invalid credentials", "danger")
        
    return render_template('auth/login.html')

@frontend_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('frontend.login'))

@frontend_bp.route('/dashboard')
def dashboard():
    if 'token' not in session:
        return redirect(url_for('frontend.login'))
    posts = PostService.get_all_posts()
    return render_template('posts/index.html', posts=posts)

@frontend_bp.route('/admin')
def admin():
    if session.get('role') != 'admin':
        flash("Admin access required", "danger")
        return redirect(url_for('frontend.dashboard'))
    users = UserService.get_all_users()
    return render_template('admin/dashboard.html', users=users)
