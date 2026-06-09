"""
Unit Tests for Todo Application API
Tests all endpoints with comprehensive coverage
"""

import pytest
import json
from app import app, db
from models import Todo


@pytest.fixture
def client():
    """Create a test client with in-memory database"""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client
            db.session.remove()
            db.drop_all()


@pytest.fixture
def sample_todo(client):
    """Create a sample todo for testing"""
    with app.app_context():
        todo = Todo(
            title="Test Todo",
            description="Test Description",
            completed=False
        )
        db.session.add(todo)
        db.session.commit()
        return todo.id


class TestHealthEndpoint:
    """Test health check endpoint"""
    
    def test_health_check(self, client):
        """Test health check returns 200 and correct structure"""
        response = client.get('/api/health')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert 'status' in data
        assert 'timestamp' in data
        assert data['status'] == 'healthy'


class TestGetTodos:
    """Test GET /api/todos endpoint"""
    
    def test_get_empty_todos(self, client):
        """Test getting todos when database is empty"""
        response = client.get('/api/todos')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 0
    
    def test_get_todos_with_data(self, client, sample_todo):
        """Test getting todos when database has data"""
        response = client.get('/api/todos')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]['title'] == "Test Todo"
        assert data[0]['description'] == "Test Description"
        assert data[0]['completed'] is False
        assert 'id' in data[0]
        assert 'created_at' in data[0]
    
    def test_get_multiple_todos(self, client):
        """Test getting multiple todos"""
        with app.app_context():
            # Create multiple todos
            for i in range(3):
                todo = Todo(
                    title=f"Todo {i}",
                    description=f"Description {i}",
                    completed=False
                )
                db.session.add(todo)
            db.session.commit()
        
        response = client.get('/api/todos')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert len(data) == 3


class TestGetSingleTodo:
    """Test GET /api/todos/<id> endpoint"""
    
    def test_get_existing_todo(self, client, sample_todo):
        """Test getting a specific todo that exists"""
        response = client.get(f'/api/todos/{sample_todo}')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['id'] == sample_todo
        assert data['title'] == "Test Todo"
        assert data['description'] == "Test Description"
    
    def test_get_nonexistent_todo(self, client):
        """Test getting a todo that doesn't exist"""
        response = client.get('/api/todos/9999')
        assert response.status_code == 404
        
        data = json.loads(response.data)
        assert 'error' in data


class TestCreateTodo:
    """Test POST /api/todos endpoint"""
    
    def test_create_todo_success(self, client):
        """Test creating a valid todo"""
        payload = {
            'title': 'New Todo',
            'description': 'New Description'
        }
        
        response = client.post(
            '/api/todos',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == 'New Todo'
        assert data['description'] == 'New Description'
        assert data['completed'] is False
        assert 'id' in data
        assert 'created_at' in data
    
    def test_create_todo_without_description(self, client):
        """Test creating a todo without description"""
        payload = {
            'title': 'Todo without description'
        }
        
        response = client.post(
            '/api/todos',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == 'Todo without description'
        assert data['description'] is None
    
    def test_create_todo_no_data(self, client):
        """Test creating a todo without any data"""
        response = client.post(
            '/api/todos',
            data=json.dumps({}),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_create_todo_empty_title(self, client):
        """Test creating a todo with empty title"""
        payload = {
            'title': '',
            'description': 'Description'
        }
        
        response = client.post(
            '/api/todos',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert 'Title is required' in data['error']
    
    def test_create_todo_title_too_long(self, client):
        """Test creating a todo with title exceeding max length"""
        payload = {
            'title': 'x' * 201,  # 201 characters
            'description': 'Description'
        }
        
        response = client.post(
            '/api/todos',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert '200 characters' in data['error']
    
    def test_create_todo_description_too_long(self, client):
        """Test creating a todo with description exceeding max length"""
        payload = {
            'title': 'Valid Title',
            'description': 'x' * 1001  # 1001 characters
        }
        
        response = client.post(
            '/api/todos',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert '1000 characters' in data['error']
    
    def test_create_todo_whitespace_title(self, client):
        """Test creating a todo with only whitespace in title"""
        payload = {
            'title': '   ',
            'description': 'Description'
        }
        
        response = client.post(
            '/api/todos',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data


class TestUpdateTodo:
    """Test PUT /api/todos/<id> endpoint"""
    
    def test_update_todo_title(self, client, sample_todo):
        """Test updating todo title"""
        payload = {
            'title': 'Updated Title'
        }
        
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Updated Title'
        assert data['description'] == 'Test Description'  # Unchanged
    
    def test_update_todo_description(self, client, sample_todo):
        """Test updating todo description"""
        payload = {
            'description': 'Updated Description'
        }
        
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['description'] == 'Updated Description'
        assert data['title'] == 'Test Todo'  # Unchanged
    
    def test_update_todo_completed(self, client, sample_todo):
        """Test updating todo completed status"""
        payload = {
            'completed': True
        }
        
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['completed'] is True
    
    def test_update_todo_all_fields(self, client, sample_todo):
        """Test updating all todo fields at once"""
        payload = {
            'title': 'Completely Updated',
            'description': 'New Description',
            'completed': True
        }
        
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Completely Updated'
        assert data['description'] == 'New Description'
        assert data['completed'] is True
    
    def test_update_nonexistent_todo(self, client):
        """Test updating a todo that doesn't exist"""
        payload = {
            'title': 'Updated Title'
        }
        
        response = client.put(
            '/api/todos/9999',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_update_todo_no_data(self, client, sample_todo):
        """Test updating todo without any data"""
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps({}),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_update_todo_invalid_title(self, client, sample_todo):
        """Test updating todo with invalid title"""
        payload = {
            'title': ''
        }
        
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_update_todo_invalid_completed_type(self, client, sample_todo):
        """Test updating todo with invalid completed type"""
        payload = {
            'completed': 'not a boolean'
        }
        
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert 'boolean' in data['error'].lower()
    
    def test_update_todo_title_too_long(self, client, sample_todo):
        """Test updating todo with title exceeding max length"""
        payload = {
            'title': 'x' * 201
        }
        
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_update_todo_description_too_long(self, client, sample_todo):
        """Test updating todo with description exceeding max length"""
        payload = {
            'description': 'x' * 1001
        }
        
        response = client.put(
            f'/api/todos/{sample_todo}',
            data=json.dumps(payload),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data


class TestDeleteTodo:
    """Test DELETE /api/todos/<id> endpoint"""
    
    def test_delete_existing_todo(self, client, sample_todo):
        """Test deleting an existing todo"""
        response = client.delete(f'/api/todos/{sample_todo}')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert 'message' in data
        assert 'deleted successfully' in data['message']
        
        # Verify todo is actually deleted
        get_response = client.get(f'/api/todos/{sample_todo}')
        assert get_response.status_code == 404
    
    def test_delete_nonexistent_todo(self, client):
        """Test deleting a todo that doesn't exist"""
        response = client.delete('/api/todos/9999')
        assert response.status_code == 404
        
        data = json.loads(response.data)
        assert 'error' in data


class TestErrorHandlers:
    """Test error handlers"""
    
    def test_404_handler(self, client):
        """Test 404 error handler"""
        response = client.get('/api/nonexistent')
        assert response.status_code == 404
        
        data = json.loads(response.data)
        assert 'error' in data


class TestTodoModel:
    """Test Todo model methods"""
    
    def test_todo_repr(self, client):
        """Test Todo __repr__ method"""
        with app.app_context():
            todo = Todo(title="Test", description="Desc", completed=False)
            db.session.add(todo)
            db.session.commit()
            
            assert 'Test' in repr(todo)
            assert str(todo.id) in repr(todo)
    
    def test_todo_to_dict(self, client):
        """Test Todo to_dict method"""
        with app.app_context():
            todo = Todo(title="Test", description="Desc", completed=False)
            db.session.add(todo)
            db.session.commit()
            
            todo_dict = todo.to_dict()
            assert 'id' in todo_dict
            assert todo_dict['title'] == 'Test'
            assert todo_dict['description'] == 'Desc'
            assert todo_dict['completed'] is False
            assert 'created_at' in todo_dict
    
    def test_validate_title_valid(self):
        """Test title validation with valid input"""
        is_valid, error = Todo.validate_title("Valid Title")
        assert is_valid is True
        assert error is None
    
    def test_validate_title_empty(self):
        """Test title validation with empty string"""
        is_valid, error = Todo.validate_title("")
        assert is_valid is False
        assert error is not None
    
    def test_validate_title_too_long(self):
        """Test title validation with too long string"""
        is_valid, error = Todo.validate_title("x" * 201)
        assert is_valid is False
        assert error is not None
    
    def test_validate_description_valid(self):
        """Test description validation with valid input"""
        is_valid, error = Todo.validate_description("Valid description")
        assert is_valid is True
        assert error is None
    
    def test_validate_description_none(self):
        """Test description validation with None"""
        is_valid, error = Todo.validate_description(None)
        assert is_valid is True
        assert error is None
    
    def test_validate_description_too_long(self):
        """Test description validation with too long string"""
        is_valid, error = Todo.validate_description("x" * 1001)
        assert is_valid is False
        assert error is not None


class TestDatabaseOperations:
    """Test database operations and edge cases"""
    
    def test_multiple_operations(self, client):
        """Test multiple CRUD operations in sequence"""
        # Create
        payload = {'title': 'Test Todo', 'description': 'Test'}
        response = client.post(
            '/api/todos',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 201
        todo_id = json.loads(response.data)['id']
        
        # Read
        response = client.get(f'/api/todos/{todo_id}')
        assert response.status_code == 200
        
        # Update
        payload = {'completed': True}
        response = client.put(
            f'/api/todos/{todo_id}',
            data=json.dumps(payload),
            content_type='application/json'
        )
        assert response.status_code == 200
        
        # Delete
        response = client.delete(f'/api/todos/{todo_id}')
        assert response.status_code == 200
        
        # Verify deletion
        response = client.get(f'/api/todos/{todo_id}')
        assert response.status_code == 404

# Made with Bob
