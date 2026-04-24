# coding=utf-8
"""
Professional Task Manager API
Flask backend for the Task Manager application with user authentication and task management.
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from datetime import datetime, timedelta
import json
import os
from functools import wraps
import hashlib

app = Flask(__name__)

# Configuration
app.config['JWT_SECRET_KEY'] = 'your-secret-key-change-this-in-production'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=30)

# Initialize extensions
CORS(app)
jwt = JWTManager(app)

# Data files
USERS_FILE = 'users_data.json'
TASKS_FILE = 'tasks_data.json'


class StorageManager:
    """Handles file-based storage operations"""
    
    @staticmethod
    def load_json(filename):
        """Load JSON from file"""
        try:
            if os.path.exists(filename):
                with open(filename, 'r') as f:
                    return json.load(f)
        except (IOError, json.JSONDecodeError):
            pass
        return {}

    @staticmethod
    def save_json(filename, data):
        """Save JSON to file"""
        try:
            with open(filename, 'w') as f:
                json.dump(data, f, indent=2)
            return True
        except IOError:
            return False


class UserManager:
    """Manages user operations"""
    
    @staticmethod
    def hash_password(password):
        """Hash password with SHA256"""
        return hashlib.sha256(password.encode()).hexdigest()

    @staticmethod
    def get_users():
        """Get all users"""
        return StorageManager.load_json(USERS_FILE)

    @staticmethod
    def get_user(username):
        """Get user by username"""
        users = UserManager.get_users()
        return users.get(username)

    @staticmethod
    def user_exists(username):
        """Check if user exists"""
        return UserManager.get_user(username) is not None

    @staticmethod
    def create_user(username, email, password):
        """Create new user"""
        if UserManager.user_exists(username):
            return None
        
        users = UserManager.get_users()
        users[username] = {
            'email': email,
            'password': UserManager.hash_password(password),
            'created_at': datetime.now().isoformat()
        }
        StorageManager.save_json(USERS_FILE, users)
        return users[username]

    @staticmethod
    def authenticate_user(username, password):
        """Authenticate user"""
        user = UserManager.get_user(username)
        if user and user['password'] == UserManager.hash_password(password):
            return True
        return False


class TaskManager:
    """Manages task operations"""
    
    @staticmethod
    def get_tasks(username):
        """Get all tasks for a user"""
        tasks = StorageManager.load_json(TASKS_FILE)
        user_tasks = tasks.get(username, {})
        return user_tasks

    @staticmethod
    def get_task(username, task_id):
        """Get specific task"""
        tasks = TaskManager.get_tasks(username)
        return tasks.get(task_id)

    @staticmethod
    def create_task(username, title, description, priority='MEDIUM', category='General', due_date=None):
        """Create new task"""
        tasks_data = StorageManager.load_json(TASKS_FILE)
        
        if username not in tasks_data:
            tasks_data[username] = {}
        
        task_id = str(max([int(tid) for tid in tasks_data[username].keys()], default=0) + 1)
        
        task = {
            'id': task_id,
            'title': title,
            'description': description,
            'priority': priority,
            'category': category,
            'completed': False,
            'created_at': datetime.now().isoformat(),
            'completed_at': None,
            'due_date': due_date
        }
        
        tasks_data[username][task_id] = task
        StorageManager.save_json(TASKS_FILE, tasks_data)
        return task

    @staticmethod
    def update_task(username, task_id, **kwargs):
        """Update task"""
        tasks_data = StorageManager.load_json(TASKS_FILE)
        
        if username not in tasks_data or task_id not in tasks_data[username]:
            return None
        
        task = tasks_data[username][task_id]
        
        allowed_fields = ['title', 'description', 'priority', 'category', 'due_date']
        for field, value in kwargs.items():
            if field in allowed_fields:
                task[field] = value
        
        StorageManager.save_json(TASKS_FILE, tasks_data)
        return task

    @staticmethod
    def mark_task_completed(username, task_id):
        """Mark task as completed"""
        tasks_data = StorageManager.load_json(TASKS_FILE)
        
        if username not in tasks_data or task_id not in tasks_data[username]:
            return None
        
        task = tasks_data[username][task_id]
        task['completed'] = True
        task['completed_at'] = datetime.now().isoformat()
        
        StorageManager.save_json(TASKS_FILE, tasks_data)
        return task

    @staticmethod
    def mark_task_incomplete(username, task_id):
        """Mark task as incomplete"""
        tasks_data = StorageManager.load_json(TASKS_FILE)
        
        if username not in tasks_data or task_id not in tasks_data[username]:
            return None
        
        task = tasks_data[username][task_id]
        task['completed'] = False
        task['completed_at'] = None
        
        StorageManager.save_json(TASKS_FILE, tasks_data)
        return task

    @staticmethod
    def delete_task(username, task_id):
        """Delete task"""
        tasks_data = StorageManager.load_json(TASKS_FILE)
        
        if username not in tasks_data or task_id not in tasks_data[username]:
            return False
        
        del tasks_data[username][task_id]
        StorageManager.save_json(TASKS_FILE, tasks_data)
        return True

    @staticmethod
    def get_filtered_tasks(username, category=None, priority=None, search=None, show_completed=True):
        """Get filtered tasks"""
        tasks = TaskManager.get_tasks(username)
        filtered = list(tasks.values())
        
        # Filter by completion status
        if not show_completed:
            filtered = [t for t in filtered if not t['completed']]
        
        # Filter by category
        if category:
            filtered = [t for t in filtered if t.get('category') == category]
        
        # Filter by priority
        if priority:
            filtered = [t for t in filtered if t.get('priority') == priority]
        
        # Search in title and description
        if search:
            search_lower = search.lower()
            filtered = [t for t in filtered if 
                       search_lower in t['title'].lower() or 
                       search_lower in t['description'].lower()]
        
        # Sort: incomplete first, then by priority
        priority_order = {'HIGH': 3, 'MEDIUM': 2, 'LOW': 1}
        filtered.sort(key=lambda t: (t['completed'], -priority_order.get(t.get('priority', 'MEDIUM'), 0)))
        
        return filtered


# ============= AUTH ENDPOINTS =============

@app.route('/api/auth/register', methods=['POST'])
def register():
    """Register new user"""
    data = request.get_json()
    
    if not data or not all(k in data for k in ['username', 'email', 'password']):
        return jsonify({'error': 'Missing required fields'}), 400
    
    username = data['username'].strip()
    email = data['email'].strip()
    password = data['password']
    
    # Validation
    if len(username) < 3:
        return jsonify({'error': 'Username must be at least 3 characters'}), 400
    if len(password) < 6:
        return jsonify({'error': 'Password must be at least 6 characters'}), 400
    if not email or '@' not in email:
        return jsonify({'error': 'Invalid email'}), 400
    
    if UserManager.user_exists(username):
        return jsonify({'error': 'Username already exists'}), 409
    
    user = UserManager.create_user(username, email, password)
    if not user:
        return jsonify({'error': 'Failed to create user'}), 500
    
    access_token = create_access_token(identity=username)
    return jsonify({
        'message': 'User registered successfully',
        'access_token': access_token,
        'user': {'username': username, 'email': email}
    }), 201


@app.route('/api/auth/login', methods=['POST'])
def login():
    """Login user"""
    data = request.get_json()
    
    if not data or not all(k in data for k in ['username', 'password']):
        return jsonify({'error': 'Missing username or password'}), 400
    
    username = data['username']
    password = data['password']
    
    if not UserManager.authenticate_user(username, password):
        return jsonify({'error': 'Invalid username or password'}), 401
    
    user = UserManager.get_user(username)
    access_token = create_access_token(identity=username)
    
    return jsonify({
        'message': 'Login successful',
        'access_token': access_token,
        'user': {'username': username, 'email': user['email']}
    }), 200


# ============= TASK ENDPOINTS =============

@app.route('/api/tasks', methods=['GET'])
@jwt_required()
def get_tasks():
    """Get all tasks with optional filtering"""
    username = get_jwt_identity()
    
    # Get query parameters
    category = request.args.get('category')
    priority = request.args.get('priority')
    search = request.args.get('search')
    show_completed = request.args.get('completed', 'true').lower() == 'true'
    
    tasks = TaskManager.get_filtered_tasks(username, category, priority, search, show_completed)
    return jsonify({'tasks': tasks, 'count': len(tasks)}), 200


@app.route('/api/tasks', methods=['POST'])
@jwt_required()
def create_task():
    """Create new task"""
    username = get_jwt_identity()
    data = request.get_json()
    
    if not data or not all(k in data for k in ['title', 'description']):
        return jsonify({'error': 'Missing required fields'}), 400
    
    title = data['title'].strip()
    description = data['description'].strip()
    priority = data.get('priority', 'MEDIUM').upper()
    category = data.get('category', 'General').strip()
    due_date = data.get('due_date')
    
    # Validation
    if len(title) == 0 or len(title) > 100:
        return jsonify({'error': 'Title must be between 1 and 100 characters'}), 400
    if len(description) == 0 or len(description) > 500:
        return jsonify({'error': 'Description must be between 1 and 500 characters'}), 400
    if priority not in ['LOW', 'MEDIUM', 'HIGH']:
        return jsonify({'error': 'Invalid priority'}), 400
    
    task = TaskManager.create_task(username, title, description, priority, category, due_date)
    return jsonify({'message': 'Task created', 'task': task}), 201


@app.route('/api/tasks/<task_id>', methods=['GET'])
@jwt_required()
def get_task(task_id):
    """Get specific task"""
    username = get_jwt_identity()
    task = TaskManager.get_task(username, task_id)
    
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    return jsonify({'task': task}), 200


@app.route('/api/tasks/<task_id>', methods=['PUT'])
@jwt_required()
def update_task(task_id):
    """Update task"""
    username = get_jwt_identity()
    data = request.get_json()
    
    task = TaskManager.get_task(username, task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    # Validate data
    if 'title' in data and (len(data['title']) == 0 or len(data['title']) > 100):
        return jsonify({'error': 'Invalid title'}), 400
    if 'priority' in data and data['priority'].upper() not in ['LOW', 'MEDIUM', 'HIGH']:
        return jsonify({'error': 'Invalid priority'}), 400
    
    update_data = {}
    for key in ['title', 'description', 'priority', 'category', 'due_date']:
        if key in data:
            update_data[key] = data[key]
    
    task = TaskManager.update_task(username, task_id, **update_data)
    return jsonify({'message': 'Task updated', 'task': task}), 200


@app.route('/api/tasks/<task_id>/complete', methods=['PUT'])
@jwt_required()
def complete_task(task_id):
    """Mark task as completed"""
    username = get_jwt_identity()
    
    task = TaskManager.get_task(username, task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    task = TaskManager.mark_task_completed(username, task_id)
    return jsonify({'message': 'Task marked complete', 'task': task}), 200


@app.route('/api/tasks/<task_id>/incomplete', methods=['PUT'])
@jwt_required()
def incomplete_task(task_id):
    """Mark task as incomplete"""
    username = get_jwt_identity()
    
    task = TaskManager.get_task(username, task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    task = TaskManager.mark_task_incomplete(username, task_id)
    return jsonify({'message': 'Task marked incomplete', 'task': task}), 200


@app.route('/api/tasks/<task_id>', methods=['DELETE'])
@jwt_required()
def delete_task(task_id):
    """Delete task"""
    username = get_jwt_identity()
    
    if not TaskManager.get_task(username, task_id):
        return jsonify({'error': 'Task not found'}), 404
    
    TaskManager.delete_task(username, task_id)
    return jsonify({'message': 'Task deleted'}), 200


# ============= UTILITY ENDPOINTS =============

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()}), 200


@app.route('/api/user/profile', methods=['GET'])
@jwt_required()
def get_profile():
    """Get user profile"""
    username = get_jwt_identity()
    user = UserManager.get_user(username)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    return jsonify({
        'user': {
            'username': username,
            'email': user['email'],
            'created_at': user['created_at']
        }
    }), 200


# ============= ERROR HANDLERS =============

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
