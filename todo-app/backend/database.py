"""
Database Configuration
Handles SQLAlchemy database initialization
"""

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def init_db(app):
    """Initialize the database with the Flask application"""
    db.init_app(app)
    
    with app.app_context():
        # Import models here to avoid circular imports
        from models import Todo
        
        # Create all tables
        db.create_all()
        print("✅ Database initialized successfully!")

# Made with Bob
