from flask import Flask, request, jsonify
from datetime import datetime
import json
import os

app = Flask(__name__)

TASKS_FILE = 'tasks.json'

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

def validate_task_input(data):
    if not isinstance(data, dict):
        return False, "Request must be JSON"
    if 'title' not in data or not isinstance(data.get('title'), str):
        return False, "Field 'title' is required and must be a string"
    if not data.get('title').strip():
        return False, "Title cannot be empty"
    if len(data.get('title', '').strip()) > 200:
        return False, "Title cannot exceed 200 characters"
    if 'description' in data and not isinstance(data.get('description'), str):
        return False, "Description must be a string"
    return True, None

@app.route('/tasks', methods=['GET'])
def get_tasks():
    try:
        tasks = load_tasks()
        return jsonify({
            'success': True,
            'data': tasks,
            'count': len(tasks)
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': 'Failed to retrieve tasks'
        }), 500

@app.route('/tasks', methods=['POST'])
def create_task():
    try:
        data = request.get_json()

        is_valid, error_msg = validate_task_input(data)
        if not is_valid:
            return jsonify({
                'success': False,
                'error': error_msg
            }), 400

        tasks = load_tasks()

        task_id = max([t.get('id', 0) for t in tasks], default=0) + 1

        new_task = {
            'id': task_id,
            'title': data['title'].strip(),
            'description': data.get('description', '').strip(),
            'completed': False,
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }

        tasks.append(new_task)
        save_tasks(tasks)

        return jsonify({
            'success': True,
            'message': 'Task created successfully',
            'data': new_task
        }), 201
    except Exception as e:
        return jsonify({
            'success': False,
            'error': 'Failed to create task'
        }), 500

@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    try:
        tasks = load_tasks()
        task = next((t for t in tasks if t['id'] == task_id), None)

        if not task:
            return jsonify({
                'success': False,
                'error': f'Task with ID {task_id} not found'
            }), 404

        return jsonify({
            'success': True,
            'data': task
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': 'Failed to retrieve task'
        }), 500

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    try:
        data = request.get_json()

        if not data:
            return jsonify({
                'success': False,
                'error': 'Request body cannot be empty'
            }), 400

        if 'title' in data:
            is_valid, error_msg = validate_task_input(data)
            if not is_valid:
                return jsonify({
                    'success': False,
                    'error': error_msg
                }), 400

        tasks = load_tasks()
        task = next((t for t in tasks if t['id'] == task_id), None)

        if not task:
            return jsonify({
                'success': False,
                'error': f'Task with ID {task_id} not found'
            }), 404

        if 'title' in data:
            task['title'] = data['title'].strip()
        if 'description' in data:
            task['description'] = data['description'].strip()
        if 'completed' in data:
            if not isinstance(data['completed'], bool):
                return jsonify({
                    'success': False,
                    'error': 'Field "completed" must be a boolean'
                }), 400
            task['completed'] = data['completed']

        task['updated_at'] = datetime.now().isoformat()

        save_tasks(tasks)

        return jsonify({
            'success': True,
            'message': 'Task updated successfully',
            'data': task
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': 'Failed to update task'
        }), 500

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    try:
        tasks = load_tasks()
        task = next((t for t in tasks if t['id'] == task_id), None)

        if not task:
            return jsonify({
                'success': False,
                'error': f'Task with ID {task_id} not found'
            }), 404

        tasks = [t for t in tasks if t['id'] != task_id]
        save_tasks(tasks)

        return jsonify({
            'success': True,
            'message': f'Task with ID {task_id} deleted successfully'
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': 'Failed to delete task'
        }), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'success': True,
        'status': 'API is running'
    }), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404

@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({
        'success': False,
        'error': 'Method not allowed'
    }), 405

if __name__ == '__main__':
    app.run(debug=True, port=5001)
