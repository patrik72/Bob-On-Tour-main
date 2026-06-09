# Manual API Testing Guide

This guide provides individual curl commands to test each API endpoint manually.

**Prerequisites:** Make sure the Flask application is running on port 5001:
```bash
cd todo-app/backend
python3.11 app.py
```

---

## 🧪 Test Commands

### 1. Health Check
**Test:** Verify the API is running

```bash
curl -X GET http://localhost:5001/api/health
```

**Expected Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-06-09T08:35:00.000Z"
}
```

---

### 2. Get All Todos (Empty)
**Test:** Get all todos when database is empty

```bash
curl -X GET http://localhost:5001/api/todos
```

**Expected Response:**
```json
[]
```

---

### 3. Create First Todo
**Test:** Create a new todo with title and description

```bash
curl -X POST http://localhost:5001/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries","description":"Milk, eggs, bread"}'
```

**Expected Response:**
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-06-09T08:35:00.000Z"
}
```

---

### 4. Create Second Todo
**Test:** Create another todo

```bash
curl -X POST http://localhost:5001/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Finish project","description":"Complete the todo app"}'
```

**Expected Response:**
```json
{
  "id": 2,
  "title": "Finish project",
  "description": "Complete the todo app",
  "completed": false,
  "created_at": "2026-06-09T08:36:00.000Z"
}
```

---

### 5. Get All Todos (With Data)
**Test:** Get all todos after creating some

```bash
curl -X GET http://localhost:5001/api/todos
```

**Expected Response:**
```json
[
  {
    "id": 2,
    "title": "Finish project",
    "description": "Complete the todo app",
    "completed": false,
    "created_at": "2026-06-09T08:36:00.000Z"
  },
  {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "completed": false,
    "created_at": "2026-06-09T08:35:00.000Z"
  }
]
```

---

### 6. Get Specific Todo
**Test:** Get a single todo by ID (replace `1` with actual ID)

```bash
curl -X GET http://localhost:5001/api/todos/1
```

**Expected Response:**
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "created_at": "2026-06-09T08:35:00.000Z"
}
```

---

### 7. Update Todo - Mark as Completed
**Test:** Update a todo's completed status (replace `1` with actual ID)

```bash
curl -X PUT http://localhost:5001/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed":true}'
```

**Expected Response:**
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": true,
  "created_at": "2026-06-09T08:35:00.000Z"
}
```

---

### 8. Update Todo - Change Title and Description
**Test:** Update multiple fields (replace `2` with actual ID)

```bash
curl -X PUT http://localhost:5001/api/todos/2 \
  -H "Content-Type: application/json" \
  -d '{"title":"Updated Project","description":"Updated description"}'
```

**Expected Response:**
```json
{
  "id": 2,
  "title": "Updated Project",
  "description": "Updated description",
  "completed": false,
  "created_at": "2026-06-09T08:36:00.000Z"
}
```

---

### 9. Delete Todo
**Test:** Delete a todo (replace `1` with actual ID)

```bash
curl -X DELETE http://localhost:5001/api/todos/1
```

**Expected Response:**
```json
{
  "message": "Todo deleted successfully"
}
```

---

### 10. Verify Deletion
**Test:** Confirm the todo was deleted

```bash
curl -X GET http://localhost:5001/api/todos
```

**Expected Response:** (Should not include the deleted todo)
```json
[
  {
    "id": 2,
    "title": "Updated Project",
    "description": "Updated description",
    "completed": false,
    "created_at": "2026-06-09T08:36:00.000Z"
  }
]
```

---

## 🚨 Error Cases

### 11. Get Nonexistent Todo (404 Error)
**Test:** Try to get a todo that doesn't exist

```bash
curl -X GET http://localhost:5001/api/todos/9999
```

**Expected Response:**
```json
{
  "error": "Todo not found"
}
```

---

### 12. Create Todo with Empty Title (400 Error)
**Test:** Try to create a todo without a title

```bash
curl -X POST http://localhost:5001/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title":""}'
```

**Expected Response:**
```json
{
  "error": "Title is required"
}
```

---

### 13. Create Todo with Title Too Long (400 Error)
**Test:** Try to create a todo with title exceeding 200 characters

```bash
curl -X POST http://localhost:5001/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"'$(python3 -c "print('x' * 201)")'"}'
```

**Expected Response:**
```json
{
  "error": "Title must be 200 characters or less"
}
```

---

### 14. Update with Invalid Completed Type (400 Error)
**Test:** Try to update completed field with non-boolean value

```bash
curl -X PUT http://localhost:5001/api/todos/2 \
  -H "Content-Type: application/json" \
  -d '{"completed":"not a boolean"}'
```

**Expected Response:**
```json
{
  "error": "Completed must be a boolean"
}
```

---

### 15. Delete Nonexistent Todo (404 Error)
**Test:** Try to delete a todo that doesn't exist

```bash
curl -X DELETE http://localhost:5001/api/todos/9999
```

**Expected Response:**
```json
{
  "error": "Todo not found"
}
```

---

## 📊 Testing Summary

### Endpoints Tested:
- ✅ GET /api/health
- ✅ GET /api/todos
- ✅ GET /api/todos/<id>
- ✅ POST /api/todos
- ✅ PUT /api/todos/<id>
- ✅ DELETE /api/todos/<id>

### Test Scenarios:
- ✅ Success cases (200, 201)
- ✅ Not found errors (404)
- ✅ Validation errors (400)
- ✅ CRUD operations
- ✅ Partial updates
- ✅ Error handling

---

## 🎯 Quick Test Sequence

Run these commands in order for a complete test:

```bash
# 1. Health check
curl http://localhost:5001/api/health

# 2. Create todo
curl -X POST http://localhost:5001/api/todos -H "Content-Type: application/json" -d '{"title":"Test Todo","description":"Testing"}'

# 3. Get all todos
curl http://localhost:5001/api/todos

# 4. Update todo (use ID from step 2)
curl -X PUT http://localhost:5001/api/todos/1 -H "Content-Type: application/json" -d '{"completed":true}'

# 5. Delete todo
curl -X DELETE http://localhost:5001/api/todos/1

# 6. Verify deletion
curl http://localhost:5001/api/todos
```

---

## 💡 Tips

1. **Pretty Print JSON:** Pipe curl output through `python3 -m json.tool`:
   ```bash
   curl http://localhost:5001/api/todos | python3 -m json.tool
   ```

2. **Save Response:** Use `-o` flag to save response to file:
   ```bash
   curl http://localhost:5001/api/todos -o response.json
   ```

3. **Verbose Output:** Use `-v` flag for detailed request/response info:
   ```bash
   curl -v http://localhost:5001/api/health
   ```

4. **Run Automated Tests:** Use the test script:
   ```bash
   ./test_endpoints.sh