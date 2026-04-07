from ..models.video import Video
from ..models.result import UserVideo
from ..extensions import db

def get_videos():
    return Video.query.all()

def add_video(title, url):
    new_video = Video(title=title, url=url)
    db.session.add(new_video)
    db.session.commit()
    return new_video

def delete_video(v_id):
    video = Video.query.get(v_id)
    if video:
        db.session.delete(video)
        db.session.commit()
        return True
    return False

def mark_video_completed(user_id, video_id):
    uv = UserVideo.query.filter_by(user_id=user_id, video_id=video_id).first()
    if not uv:
        uv = UserVideo(user_id=user_id, video_id=video_id, completed=True)
        db.session.add(uv)
    else:
        uv.completed = True
    db.session.commit()
    
    # Check if all videos are completed
    total_videos = Video.query.count()
    completed_videos = UserVideo.query.filter_by(user_id=user_id, completed=True).count()
    
    if total_videos > 0 and completed_videos >= total_videos:
        from ..models.result import Result
        res = Result.query.filter_by(user_id=user_id).first()
        if res:
            res.video_completed = True
            db.session.commit()
            
    return True
