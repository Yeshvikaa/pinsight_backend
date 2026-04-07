from ..models.question import Question
from ..extensions import db

def get_questions(q_type=None):
    if q_type:
        return Question.query.filter((Question.type == q_type) | (Question.type == 'both')).all()
    return Question.query.all()

def add_question(data):
    new_q = Question(
        question=data['question'],
        option1=data['option1'],
        option2=data['option2'],
        option3=data['option3'],
        option4=data['option4'],
        correct_answer=data['correct_answer'],
        type=data['type']
    )
    db.session.add(new_q)
    db.session.commit()
    return new_q

def update_question(q_id, data):
    q = Question.query.get(q_id)
    if not q: return None
    q.question = data.get('question', q.question)
    q.option1 = data.get('option1', q.option1)
    q.option2 = data.get('option2', q.option2)
    q.option3 = data.get('option3', q.option3)
    q.option4 = data.get('option4', q.option4)
    q.correct_answer = data.get('correct_answer', q.correct_answer)
    q.type = data.get('type', q.type)
    db.session.commit()
    return q
