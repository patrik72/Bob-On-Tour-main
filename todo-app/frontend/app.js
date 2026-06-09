// API Configuration
const API_BASE_URL = 'http://localhost:5001/api';

// State Management
let todos = [];
let currentFilter = 'all';

// DOM Elements
const todoForm = document.getElementById('todoForm');
const todoTitle = document.getElementById('todoTitle');
const todoDescription = document.getElementById('todoDescription');
const todoList = document.getElementById('todoList');
const loadingSpinner = document.getElementById('loadingSpinner');
const errorMessage = document.getElementById('errorMessage');
const emptyState = document.getElementById('emptyState');
const filterButtons = document.querySelectorAll('.filter-btn');
const toast = document.getElementById('toast');

// Stats Elements
const totalTodosEl = document.getElementById('totalTodos');
const completedTodosEl = document.getElementById('completedTodos');
const pendingTodosEl = document.getElementById('pendingTodos');

// Initialize App
document.addEventListener('DOMContentLoaded', () => {
    loadTodos();
    setupEventListeners();
});

// Event Listeners
function setupEventListeners() {
    // Form submission
    todoForm.addEventListener('submit', handleAddTodo);

    // Filter buttons
    filterButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            currentFilter = btn.dataset.filter;
            filterButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            renderTodos();
        });
    });
}

// API Functions
async function fetchTodos() {
    const response = await fetch(`${API_BASE_URL}/todos`);
    if (!response.ok) {
        throw new Error('Failed to fetch todos');
    }
    return await response.json();
}

async function createTodo(title, description) {
    const response = await fetch(`${API_BASE_URL}/todos`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            title: title.trim(),
            description: description.trim() || null
        })
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.error || 'Failed to create todo');
    }

    return await response.json();
}

async function updateTodo(id, updates) {
    const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(updates)
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.error || 'Failed to update todo');
    }

    return await response.json();
}

async function deleteTodo(id) {
    const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
        method: 'DELETE'
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.error || 'Failed to delete todo');
    }

    return await response.json();
}

// Load Todos
async function loadTodos() {
    try {
        showLoading(true);
        hideError();
        todos = await fetchTodos();
        renderTodos();
        updateStats();
    } catch (error) {
        console.error('Error loading todos:', error);
        showError('Failed to load todos. Please make sure the backend server is running.');
    } finally {
        showLoading(false);
    }
}

// Handle Add Todo
async function handleAddTodo(e) {
    e.preventDefault();

    const title = todoTitle.value.trim();
    const description = todoDescription.value.trim();

    if (!title) {
        showToast('Please enter a task title', 'error');
        return;
    }

    try {
        const newTodo = await createTodo(title, description);
        todos.unshift(newTodo); // Add to beginning of array
        renderTodos();
        updateStats();
        
        // Clear form
        todoForm.reset();
        
        showToast('Task added successfully!', 'success');
    } catch (error) {
        console.error('Error creating todo:', error);
        showToast(error.message, 'error');
    }
}

// Handle Toggle Complete
async function handleToggleComplete(id) {
    const todo = todos.find(t => t.id === id);
    if (!todo) return;

    try {
        const updatedTodo = await updateTodo(id, {
            completed: !todo.completed
        });

        // Update local state
        const index = todos.findIndex(t => t.id === id);
        todos[index] = updatedTodo;

        renderTodos();
        updateStats();

        const message = updatedTodo.completed ? 'Task completed! 🎉' : 'Task marked as active';
        showToast(message, 'success');
    } catch (error) {
        console.error('Error updating todo:', error);
        showToast(error.message, 'error');
    }
}

// Handle Delete Todo
async function handleDeleteTodo(id) {
    if (!confirm('Are you sure you want to delete this task?')) {
        return;
    }

    try {
        await deleteTodo(id);
        
        // Remove from local state
        todos = todos.filter(t => t.id !== id);
        
        renderTodos();
        updateStats();
        
        showToast('Task deleted successfully', 'success');
    } catch (error) {
        console.error('Error deleting todo:', error);
        showToast(error.message, 'error');
    }
}

// Render Todos
function renderTodos() {
    // Filter todos based on current filter
    let filteredTodos = todos;
    
    if (currentFilter === 'active') {
        filteredTodos = todos.filter(t => !t.completed);
    } else if (currentFilter === 'completed') {
        filteredTodos = todos.filter(t => t.completed);
    }

    // Clear list
    todoList.innerHTML = '';

    // Show empty state if no todos
    if (filteredTodos.length === 0) {
        emptyState.style.display = 'block';
        return;
    }

    emptyState.style.display = 'none';

    // Render each todo
    filteredTodos.forEach(todo => {
        const todoItem = createTodoElement(todo);
        todoList.appendChild(todoItem);
    });
}

// Create Todo Element
function createTodoElement(todo) {
    const li = document.createElement('li');
    li.className = `todo-item ${todo.completed ? 'completed' : ''}`;
    li.dataset.id = todo.id;

    const createdDate = new Date(todo.created_at).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });

    li.innerHTML = `
        <div class="todo-content">
            <input 
                type="checkbox" 
                class="todo-checkbox" 
                ${todo.completed ? 'checked' : ''}
                onchange="handleToggleComplete(${todo.id})"
            >
            <div class="todo-text">
                <div class="todo-title">${escapeHtml(todo.title)}</div>
                ${todo.description ? `<div class="todo-description">${escapeHtml(todo.description)}</div>` : ''}
                <div class="todo-meta">Created: ${createdDate}</div>
            </div>
        </div>
        <div class="todo-actions">
            <button class="btn btn-small btn-danger" onclick="handleDeleteTodo(${todo.id})">
                🗑️ Delete
            </button>
        </div>
    `;

    return li;
}

// Update Stats
function updateStats() {
    const total = todos.length;
    const completed = todos.filter(t => t.completed).length;
    const pending = total - completed;

    totalTodosEl.textContent = total;
    completedTodosEl.textContent = completed;
    pendingTodosEl.textContent = pending;
}

// UI Helper Functions
function showLoading(show) {
    loadingSpinner.style.display = show ? 'block' : 'none';
}

function showError(message) {
    errorMessage.textContent = message;
    errorMessage.style.display = 'block';
}

function hideError() {
    errorMessage.style.display = 'none';
}

function showToast(message, type = 'success') {
    toast.textContent = message;
    toast.className = `toast ${type}`;
    toast.classList.add('show');

    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// Utility Functions
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Make functions globally accessible for inline event handlers
window.handleToggleComplete = handleToggleComplete;
window.handleDeleteTodo = handleDeleteTodo;

// Made with Bob
