from app.models.post import Post
from app.extensions import db

class PostService:
    @staticmethod
    def get_all_posts():
        return Post.query.all()

    @staticmethod
    def get_post_by_id(post_id):
        return Post.query.get(post_id)

    @staticmethod
    def create_post(title, content, user_id):
        post = Post(title=title, content=content, user_id=user_id)
        db.session.add(post)
        db.session.commit()
        return post

    @staticmethod
    def update_post(post_id, title=None, content=None):
        post = Post.query.get(post_id)
        if not post:
            return None
        
        if title:
            post.title = title
        if content:
            post.content = content
            
        db.session.commit()
        return post

    @staticmethod
    def delete_post(post_id):
        post = Post.query.get(post_id)
        if not post:
            return False
        
        db.session.delete(post)
        db.session.commit()
        return True
