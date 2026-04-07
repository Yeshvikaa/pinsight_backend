from ..extensions import ma
from marshmallow import fields

class UserSchema(ma.Schema):
    class Meta:
        fields = ("id", "name", "email", "role")

user_schema = UserSchema()
users_schema = UserSchema(many=True)

class QuestionSchema(ma.Schema):
    class Meta:
        fields = ("id", "question", "option1", "option2", "option3", "option4", "correct_answer", "type")

question_schema = QuestionSchema()
questions_schema = QuestionSchema(many=True)

class ResultSchema(ma.Schema):
    class Meta:
        fields = ("id", "user_id", "pretest_score", "posttest_score", "attempts", "video_completed")

result_schema = ResultSchema()
results_schema = ResultSchema(many=True)
