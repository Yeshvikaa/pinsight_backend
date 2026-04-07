from flask_jwt_extended import get_jwt_identity
from flask import request
from ..models.user import User
from ..utils.response import error_response
from functools import wraps

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        if not user or user.role != 'admin':
            return error_response("Admin access required", 403)
        return f(*args, **kwargs)
    return decorated_function
