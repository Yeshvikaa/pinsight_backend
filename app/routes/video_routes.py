from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..services import video_service
from ..utils.response import success_response, error_response

bp = Blueprint('video', __name__)

@bp.route('/videos', methods=['GET'])
@jwt_required()
def get_videos():
    videos = video_service.get_videos()
    return success_response([v.to_dict() for v in videos])

@bp.route('/videos', methods=['POST'])
@jwt_required()
def add_video():
    data = request.get_json()
    v = video_service.add_video(data['title'], data['url'])
    return success_response(v.to_dict(), "Video added successfully")

@bp.route('/videos/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_video(id):
    if video_service.delete_video(id):
        return success_response(None, "Video deleted successfully")
    return error_response("Video not found")

@bp.route('/videos/complete/<int:id>', methods=['POST'])
@jwt_required()
def complete_video(id):
    user_id = get_jwt_identity()
    video_service.mark_video_completed(user_id, id)
    return success_response(None, "Video marked as completed")
