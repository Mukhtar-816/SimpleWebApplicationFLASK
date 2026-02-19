from app import create_app
from app.services.auth_service import AuthService
from app.extensions import db
from app.models.user import User

app = create_app()

with app.app_context():
    print("Testing registration...")
    # Clean up test user if exists
    test_user = User.query.filter_by(username="testuser").first()
    if test_user:
        db.session.delete(test_user)
        db.session.commit()
        print("Existing test user removed.")

    try:
        response, status = AuthService.register("testuser", "test@example.com", "password123", "admin")
        print(f"Status: {status}")
        print(f"Response: {response}")
        
        if status == 201:
            print("Successfully registered test user.")
            
            print("Testing login...")
            login_response, login_status = AuthService.login("testuser", "password123")
            print(f"Login Status: {login_status}")
            print(f"Login Response keys: {login_response.keys()}")
            
            if login_status == 200 and "access_token" in login_response:
                print("Login successful!")
            else:
                print(f"Login failed: {login_response}")
        else:
            print(f"Failed to register test user: {response}")
            
    except Exception as e:
        print(f"Error during registration: {e}")
        import traceback
        traceback.print_exc()
