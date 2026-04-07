from ..extensions import db

class Result(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    pretest_score = db.Column(db.Float, default=0.0)
    posttest_score = db.Column(db.Float, default=0.0)
    attempts = db.Column(db.Integer, default=0)
    video_completed = db.Column(db.Boolean, default=False)
    
    # Store completed videos as a JSON or a separate table if needed
    # For simplicity, let's assume video_completed means ALL videos are done.
    # If we need granularity, we can add a many-to-many relationship.
    # The requirement says "Track video completion per user in DB".
    # I will create a UserVideo completion table for better tracking.

class UserVideo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    video_id = db.Column(db.Integer, db.ForeignKey('video.id'), nullable=False)
    completed = db.Column(db.Boolean, default=False)
