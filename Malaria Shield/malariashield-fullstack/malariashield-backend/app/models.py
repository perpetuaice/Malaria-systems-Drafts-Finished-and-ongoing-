from . import db
from datetime import datetime
import json

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), default='user')
    location = db.Column(db.String(200), default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {'id': self.id, 'username': self.username, 'email': self.email, 'role': self.role, 'location': self.location}

class SymptomEntry(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    symptoms = db.Column(db.Text)  # JSON string
    duration_days = db.Column(db.Integer, default=0)
    exposure = db.Column(db.Boolean, default=False)
    score = db.Column(db.Integer, default=0)
    advice = db.Column(db.Text, default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {'id': self.id, 'user_id': self.user_id, 'symptoms': json.loads(self.symptoms or '[]'), 'duration_days': self.duration_days, 'score': self.score, 'advice': self.advice, 'created_at': self.created_at.isoformat()}

class BreedingReport(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    title = db.Column(db.String(200))
    description = db.Column(db.Text)
    latitude = db.Column(db.Float, nullable=True)
    longitude = db.Column(db.Float, nullable=True)
    image_url = db.Column(db.Text, default='')
    status = db.Column(db.String(20), default='open')  # open/resolved
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {'id': self.id, 'title': self.title, 'description': self.description, 'latitude': self.latitude, 'longitude': self.longitude, 'image_url': self.image_url, 'status': self.status, 'created_at': self.created_at.isoformat()}

class Article(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(300))
    content = db.Column(db.Text)
    author_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    def to_dict(self): return {'id': self.id, 'title': self.title, 'content': self.content, 'author_id': self.author_id}

class Volunteer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    name = db.Column(db.String(200))
    phone = db.Column(db.String(50))
    area_of_interest = db.Column(db.String(200))
    availability = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {'id': self.id, 'name': self.name, 'phone': self.phone, 'area_of_interest': self.area_of_interest, 'availability': self.availability}
