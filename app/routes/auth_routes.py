from flask import Blueprint, request
from ..services import auth_service
from ..utils.response import success_response, error_response

bp = Blueprint('auth', __name__)

@bp.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    user, msg = auth_service.signup_user(data['name'], data['email'], data['password'], data.get('role', 'user'))
    if user:
        return success_response(user.to_dict(), msg)
    return error_response(msg)

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    result, msg = auth_service.login_user(data['email'], data['password'])
    if result:
        return success_response(result, msg)
    return error_response(msg)
