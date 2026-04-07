from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token
from ..models.user import User
from ..extensions import db

def signup_user(name, email, password, role='user'):
    if User.query.filter_by(email=email).first():
        return None, "User already exists"
    
    hashed_password = generate_password_hash(password)
    new_user = User(name=name, email=email, password=hashed_password, role=role)
    db.session.add(new_user)
    db.session.commit()
    return new_user, "Signup successful"

def login_user(email, password):
    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password, password):
        return None, "Invalid credentials"
    
    access_token = create_access_token(identity=str(user.id))
    return {"token": access_token, "user": user.to_dict()}, "Login successful"
