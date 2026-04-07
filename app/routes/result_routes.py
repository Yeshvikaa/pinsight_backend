from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..services import result_service
from ..utils.response import success_response, error_response

bp = Blueprint('result', __name__)

@bp.route('/results/pretest', methods=['POST'])
@jwt_required()
def record_pretest():
    user_id = get_jwt_identity()
    data = request.get_json()
    result_service.record_pretest(user_id, data['score'])
    return success_response(None, "Pre-test score recorded")

@bp.route('/results/posttest', methods=['POST'])
@jwt_required()
def record_posttest():
    user_id = get_jwt_identity()
    data = request.get_json()
    result_service.record_posttest(user_id, data['score'])
    return success_response(None, "Post-test score recorded")

@bp.route('/results/user', methods=['GET'])
@jwt_required()
def get_user_result():
    user_id = get_jwt_identity()
    res = result_service.get_user_result(user_id)
    if res:
        return success_response({
            "pretest_score": res.pretest_score,
            "posttest_score": res.posttest_score,
            "attempts": res.attempts,
            "video_completed": res.video_completed
        })
    return error_response("No record found")

@bp.route('/results/admin', methods=['GET'])
@jwt_required()
def get_admin_results():
    results = result_service.get_all_results()
    return success_response(results)
