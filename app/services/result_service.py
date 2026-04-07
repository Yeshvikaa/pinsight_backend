from ..models.result import Result
from ..models.user import User
from ..extensions import db

def record_pretest(user_id, score):
    res = Result.query.filter_by(user_id=user_id).first()
    if not res:
        res = Result(user_id=user_id, pretest_score=score)
        db.session.add(res)
    else:
        res.pretest_score = score
    db.session.commit()
    return res

def record_posttest(user_id, score):
    res = Result.query.filter_by(user_id=user_id).first()
    if res:
        res.posttest_score = max(res.posttest_score, score)
        res.attempts += 1
        db.session.commit()
    return res

def get_user_result(user_id):
    return Result.query.filter_by(user_id=user_id).first()

def get_all_results():
    results = db.session.query(Result, User).join(User, Result.user_id == User.id).all()
    output = []
    for res, user in results:
        output.append({
            "name": user.name,
            "email": user.email,
            "pretest_score": res.pretest_score,
            "posttest_score": res.posttest_score,
            "attempts": res.attempts,
            "video_completed": res.video_completed
        })
    return output
