"""
Todo Application - Flask Backend
A secure todo application with CRUD operations
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from models import Todo
from database import db, init_db
from datetime import datetime

app = Flask(__name__)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JSON_SORT_KEYS'] = False

# Enable CORS for frontend communication
CORS(app)

# Initialize database
init_db(app)


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat()
    }), 200


@app.route('/api/todos', methods=['GET'])
def get_todos():
    """Get all todos"""
    try:
        todos = Todo.query.order_by(Todo.created_at.desc()).all()
        return jsonify([todo.to_dict() for todo in todos]), 200
    except Exception as e:
        return jsonify({'error': 'Failed to fetch todos'}), 500


@app.route('/api/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    """Get a specific todo by ID"""
    try:
        todo = Todo.query.get_or_404(todo_id)
        return jsonify(todo.to_dict()), 200
    except Exception as e:
        return jsonify({'error': 'Todo not found'}), 404


@app.route('/api/todos', methods=['POST'])
def create_todo():
    """Create a new todo"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        title = data.get('title', '').strip()
        description = data.get('description', '').strip() if data.get('description') else None
        
        # Validate title
        is_valid, error_msg = Todo.validate_title(title)
        if not is_valid:
            return jsonify({'error': error_msg}), 400
        
        # Validate description
        is_valid, error_msg = Todo.validate_description(description)
        if not is_valid:
            return jsonify({'error': error_msg}), 400
        
        # Create new todo
        todo = Todo(
            title=title,
            description=description,
            completed=False
        )
        
        db.session.add(todo)
        db.session.commit()
        
        return jsonify(todo.to_dict()), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to create todo'}), 500


@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Update an existing todo"""
    try:
        todo = Todo.query.get_or_404(todo_id)
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Update title if provided
        if 'title' in data:
            title = data['title'].strip()
            is_valid, error_msg = Todo.validate_title(title)
            if not is_valid:
                return jsonify({'error': error_msg}), 400
            todo.title = title
        
        # Update description if provided
        if 'description' in data:
            description = data['description'].strip() if data['description'] else None
            is_valid, error_msg = Todo.validate_description(description)
            if not is_valid:
                return jsonify({'error': error_msg}), 400
            todo.description = description
        
        # Update completed status if provided
        if 'completed' in data:
            if not isinstance(data['completed'], bool):
                return jsonify({'error': 'Completed must be a boolean'}), 400
            todo.completed = data['completed']
        
        db.session.commit()
        return jsonify(todo.to_dict()), 200
        
    except Exception as e:
        db.session.rollback()
        if 'not found' in str(e).lower():
            return jsonify({'error': 'Todo not found'}), 404
        return jsonify({'error': 'Failed to update todo'}), 500


@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """Delete a todo"""
    try:
        todo = Todo.query.get_or_404(todo_id)
        db.session.delete(todo)
        db.session.commit()
        return jsonify({'message': 'Todo deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        if 'not found' in str(e).lower():
            return jsonify({'error': 'Todo not found'}), 404
        return jsonify({'error': 'Failed to delete todo'}), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Resource not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    db.session.rollback()
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    
    print("🚀 Starting Flask Todo Application...")
    print("📍 API available at: http://localhost:5001/api")
    print("💚 Health check: http://localhost:5001/api/health")
    
    app.run(debug=True, host='0.0.0.0', port=5001)

# Made with Bob
