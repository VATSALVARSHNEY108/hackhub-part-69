from datetime import datetime
from sqlalchemy import JSON
from database import db


class Participant(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    role = db.Column(db.String(50), nullable=False)  # Developer, Designer, PM, etc.
    experience_level = db.Column(db.String(20), nullable=False)  # Beginner, Intermediate, Advanced
    skills = db.Column(JSON, nullable=False)  # List of skills
    interests = db.Column(JSON, nullable=False)  # List of interests
    preferred_team_size = db.Column(db.Integer, default=4)
    availability = db.Column(db.String(50), nullable=False)  # Full-time, Part-time
    github_url = db.Column(db.String(200))
    linkedin_url = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    team_id = db.Column(db.Integer, db.ForeignKey('team.id'), nullable=True)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'role': self.role,
            'experience_level': self.experience_level,
            'skills': self.skills,
            'interests': self.interests,
            'preferred_team_size': self.preferred_team_size,
            'availability': self.availability,
            'github_url': self.github_url,
            'linkedin_url': self.linkedin_url,
            'team_id': self.team_id
        }


class Team(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    project_idea = db.Column(db.Text)
    tech_stack = db.Column(JSON)  # List of technologies
    balance_score = db.Column(db.Float, default=0.0)  # Team balance metric
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    hackathon_id = db.Column(db.Integer, db.ForeignKey('hackathon.id'), nullable=True)

    participants = db.relationship('Participant', backref='team', lazy=True)

    def to_dict(self):
        participants_list = []
        try:
            for p in self.participants:
                participants_list.append(p)
        except (AttributeError, TypeError):
            pass
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'project_idea': self.project_idea,
            'tech_stack': self.tech_stack,
            'balance_score': self.balance_score,
            'participant_count': len(participants_list),
            'participants': [p.to_dict() for p in participants_list],
            'hackathon_id': self.hackathon_id
        }


class Hackathon(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)  # Changed from 'name' to 'title' to match scraper
    description = db.Column(db.Text)
    platform = db.Column(db.String(100), nullable=False)  # Devpost, HackerEarth, etc.
    start_date = db.Column(db.DateTime, nullable=True)
    end_date = db.Column(db.DateTime, nullable=True)
    location = db.Column(db.String(200), default='Virtual')
    themes = db.Column(JSON, nullable=True)  # List of themes/categories
    prize_pool = db.Column(db.String(200))
    registration_url = db.Column(db.String(500))  # Link to register
    status = db.Column(db.String(50), default='active')  # active, upcoming, ended
    max_team_size = db.Column(db.Integer, default=4)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    teams = db.relationship('Team', backref='hackathon', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'platform': self.platform,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'location': self.location,
            'themes': self.themes or [],
            'prize_pool': self.prize_pool,
            'registration_url': self.registration_url,
            'status': self.status,
            'max_team_size': self.max_team_size,
            'team_count': len([t for t in self.teams]) if hasattr(self.teams, '__iter__') else 0
        }


