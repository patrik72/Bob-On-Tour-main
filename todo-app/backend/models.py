"""
Database Models
Defines the Todo model with SQLAlchemy
"""

from database import db
from datetime import datetime


class Todo(db.Model):
    """
    Todo Model
    Represents a single todo item in the database
    """
    
    __tablename__ = 'todos'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    completed = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    def __repr__(self):
        """String representation of Todo"""
        return f'<Todo {self.id}: {self.title}>'
    
    def to_dict(self):
        """Convert Todo object to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    @staticmethod
    def validate_title(title):
        """Validate todo title"""
        if not title or not title.strip():
            return False, "Title is required"
        if len(title) > 200:
            return False, "Title must be 200 characters or less"
        return True, None
    
    @staticmethod
    def validate_description(description):
        """Validate todo description"""
        if description and len(description) > 1000:
            return False, "Description must be 1000 characters or less"
        return True, None

# Made with Bob
