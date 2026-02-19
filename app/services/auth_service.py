from app.models.user import User
from app.extensions import db
from flask_jwt_extended import create_access_token

class AuthService:
    @staticmethod
    def register(username, email, password, role='viewer'):
        if User.query.filter_by(username=username).first():
            return {"error": "Username already exists"}, 400
        
        if User.query.filter_by(email=email).first():
            return {"error": "Email already exists"}, 400
        
        user = User(username=username, email=email, role=role)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        return {"message": "User registered successfully"}, 201

    @staticmethod
    def login(username, password):
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            access_token = create_access_token(identity=str(user.id))
            return {"access_token": access_token}, 200
        
        return {"error": "Invalid username or password"}, 401
