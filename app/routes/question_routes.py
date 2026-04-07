from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from ..services import question_service
from ..utils.response import success_response, error_response

bp = Blueprint('question', __name__)

@bp.route('/questions', methods=['GET'])
@jwt_required()
def get_questions():
    q_type = request.args.get('type')
    questions = question_service.get_questions(q_type)
    return success_response([q.to_dict() for q in questions])

@bp.route('/questions', methods=['POST'])
@jwt_required()
def add_question():
    data = request.get_json()
    q = question_service.add_question(data)
    return success_response(q.to_dict(), "Question added successfully")

@bp.route('/questions/<int:id>', methods=['PUT'])
@jwt_required()
def update_question(id):
    data = request.get_json()
    q = question_service.update_question(id, data)
    if q:
        return success_response(q.to_dict(), "Question updated successfully")
    return error_response("Question not found")
