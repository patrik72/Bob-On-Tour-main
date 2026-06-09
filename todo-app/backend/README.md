# Todo Application - Flask Backend

A secure Flask REST API for managing todos with CRUD operations.

## Features

- ✅ Create, Read, Update, Delete todos
- ✅ SQLAlchemy ORM (prevents SQL injection)
- ✅ Input validation
- ✅ CORS enabled for frontend communication
- ✅ RESTful API design
- ✅ Error handling

## Setup Instructions

### 1. Create Virtual Environment

```bash
cd todo-app/backend
python3 -m venv venv
```

### 2. Activate Virtual Environment

**macOS/Linux:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

The API will be available at `http://localhost:5000/api`

## API Endpoints

### Health Check
```
GET /api/health
```

### Get All Todos
```
GET /api/todos
```

### Get Single Todo
```
GET /api/todos/<id>
```

### Create Todo
```
POST /api/todos
Content-Type: application/json

{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```

### Update Todo
```
PUT /api/todos/<id>
Content-Type: application/json

{
  "title": "Updated title",
  "description": "Updated description",
  "completed": true
}
```

### Delete Todo
```
DELETE /api/todos/<id>
```

## Database Schema

**Todo Table:**
- `id` (Integer, Primary Key)
- `title` (String, max 200 chars, required)
- `description` (Text, optional)
- `completed` (Boolean, default: false)
- `created_at` (DateTime, auto-generated)

## Validation Rules

- **Title**: Required, 1-200 characters
- **Description**: Optional, max 1000 characters
- **Completed**: Boolean only

## Security Features

- Input validation on all endpoints
- SQLAlchemy ORM with parameterized queries
- Generic error messages (no stack traces exposed)
- CORS configuration
- Type checking for boolean fields

## Testing with curl

**Create a todo:**
```bash
curl -X POST http://localhost:5000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Todo","description":"This is a test"}'
```

**Get all todos:**
```bash
curl http://localhost:5000/api/todos
```

**Update a todo:**
```bash
curl -X PUT http://localhost:5000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed":true}'
```

**Delete a todo:**
```bash
curl -X DELETE http://localhost:5000/api/todos/1
```

## Project Structure

```
backend/
├── app.py              # Main Flask application
├── models.py           # SQLAlchemy models
├── database.py         # Database configuration
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Dependencies

- Flask 3.0.0 - Web framework
- Flask-SQLAlchemy 3.1.1 - ORM
- Flask-CORS 4.0.0 - CORS support
- python-dotenv 1.0.0 - Environment variables

## Development

The application runs in debug mode by default. For production:
1. Set `debug=False` in `app.run()`
2. Use a production WSGI server (gunicorn, uwsgi)
3. Configure proper CORS origins
4. Use PostgreSQL or MySQL instead of SQLite