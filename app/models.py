from app import db
from datetime import datetime

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    sessions = db.relationship("StudySession", backref="user", lazy=True)

    def __repr__(self):
        return f"<User {self.username}>"

class StudySession(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    subject = db.Column(db.String(120), nullable=False)
    duration = db.Column(db.Integer, nullable=False)
    date = db.Column(db.Date, nullable=False)
    notes = db.Column(db.Text, nullable=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    category = db.Column(db.String(20), nullable=True)

    def __repr__(self):
        return f"<StudySession {self.subject} - {self.date}min>"

#Two things worth understanding here. First, db.relationship on the User model means you can do user.sessions to get all their study sessions — SQLAlchemy handles the JOIN for you. Second, ForeignKey("user.id") on StudySession is what links each session to the user who created it. This is a one-to-many relationship: one user, many sessions.