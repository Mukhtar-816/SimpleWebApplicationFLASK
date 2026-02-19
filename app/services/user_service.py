from app.models.user import User
from app.extensions import db

class UserService:
    @staticmethod
    def get_all_users():
        return User.query.all()

    @staticmethod
    def get_user_by_id(user_id):
        return User.query.get(user_id)

    @staticmethod
    def update_user_role(user_id, new_role):
        user = User.query.get(user_id)
        if not user:
            return None
        
        user.role = new_role
        db.session.commit()
        return user

    @staticmethod
    def delete_user(user_id):
        user = User.query.get(user_id)
        if not user:
            return False
            
        db.session.delete(user)
        db.session.commit()
        return True
